"""Binary glTF (.glb): reading the decompiler's model rips, writing meshes and models for the
level builder and build-actor."""

import base64
import colorsys
import hashlib
import json
import math
import os
import struct
import zlib

from . import geometry
from . import hull
from .files import write_if_changed

GENERATOR = "level_port"

GLTF_TYPES = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}
GLTF_FORMATS = {5126: ("f", 4), 5125: ("I", 4), 5123: ("H", 2), 5121: ("B", 1)}


# reading #########################################################################################


def read_glb(path):
    """(gltf json, file data, offset of the binary chunk's data)."""
    data = open(path, "rb").read()
    json_len = struct.unpack_from("<I", data, 12)[0]
    gltf = json.loads(data[20:20 + json_len])
    bin_start = 20 + json_len + 8
    return gltf, data, bin_start


def read_accessor(gltf, data, bin_start, idx):
    """An accessor's values: tuples, or numbers for a scalar accessor."""
    acc = gltf["accessors"][idx]
    view = gltf["bufferViews"][acc["bufferView"]]
    fmt, size = GLTF_FORMATS[acc["componentType"]]
    n = GLTF_TYPES[acc["type"]]
    stride = view.get("byteStride", size * n)
    base = bin_start + view.get("byteOffset", 0) + acc.get("byteOffset", 0)
    out = []
    for i in range(acc["count"]):
        vals = struct.unpack_from("<%d%s" % (n, fmt), data, base + i * stride)
        out.append(vals if n > 1 else vals[0])
    return out


def load_glb(path):
    """(gltf json, read) of a .glb file: read(accessor index) is the accessor's values, as
    tuples."""
    data = open(path, "rb").read()
    json_len = struct.unpack_from("<I", data, 12)[0]
    gltf = json.loads(data[20:20 + json_len])
    bin_start = 20 + json_len + 8
    bin_len = struct.unpack_from("<I", data, 20 + json_len)[0]
    blob = bytes(data[bin_start:bin_start + bin_len])

    def read(idx):
        acc = gltf["accessors"][idx]
        view = gltf["bufferViews"][acc["bufferView"]]
        fmt, size = GLTF_FORMATS[acc["componentType"]]
        n = GLTF_TYPES[acc["type"]]
        stride = view.get("byteStride", size * n)
        base = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
        return [struct.unpack_from("<%d%s" % (n, fmt), blob, base + i * stride)
                for i in range(acc["count"])]

    return gltf, read


def png_decode(data):
    """(width, height, pixels) of an 8 bit RGB or RGBA PNG (the rips' textures): pixels is a
    bytearray of RGBA, row after row."""
    width, height, depth, color = struct.unpack(">IIBB", data[16:26])
    channels = {2: 3, 6: 4}.get(color)
    if depth != 8 or not channels:
        raise ValueError(f"PNG of bit depth {depth}, color type {color}: only 8 bit RGB(A)")
    pos, idat = 8, b""
    while pos < len(data):
        size, kind = struct.unpack(">I4s", data[pos:pos + 8])
        if kind == b"IDAT":
            idat += data[pos + 8:pos + 8 + size]
        pos += 12 + size
    raw = zlib.decompress(idat)
    stride = width * channels
    prev = bytearray(stride)
    out = bytearray()
    for y in range(height):
        kind = raw[y * (stride + 1)]
        row = bytearray(raw[y * (stride + 1) + 1:(y + 1) * (stride + 1)])
        for i in range(stride):
            a = row[i - channels] if i >= channels else 0
            b = prev[i]
            c = prev[i - channels] if i >= channels else 0
            if kind == 1:
                row[i] = (row[i] + a) & 255
            elif kind == 2:
                row[i] = (row[i] + b) & 255
            elif kind == 3:
                row[i] = (row[i] + (a + b) // 2) & 255
            elif kind == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                row[i] = (row[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        prev = row
        if channels == 3:
            for x in range(width):
                out += row[3 * x:3 * x + 3] + b"\xff"
        else:
            out += row
    return width, height, out


def png_encode(width, height, pixels):
    """An RGBA PNG (no filter) of pixels (RGBA, row after row)."""
    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(
            ">I", zlib.crc32(kind + body) & 0xFFFFFFFF)
    stride = width * 4
    raw = b"".join(b"\0" + bytes(pixels[y * stride:(y + 1) * stride]) for y in range(height))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def recolor_pixels(pixels, hues, rotate, min_saturation):
    """Turns the hue of the texels whose hue is in hues ([lo, hi] degrees, lo may be negative: a
    window around red) and whose saturation is at least min_saturation by rotate degrees, in
    place (RGBA pixels). Returns the number of texels changed."""
    lo, hi = hues
    changed = 0
    for i in range(0, len(pixels), 4):
        h, s, v = colorsys.rgb_to_hsv(pixels[i] / 255, pixels[i + 1] / 255, pixels[i + 2] / 255)
        deg = h * 360.0
        if s >= min_saturation and (lo <= deg <= hi or lo <= deg - 360.0 <= hi):
            r, g, b = colorsys.hsv_to_rgb(((deg + rotate) % 360.0) / 360.0, s, v)
            pixels[i:i + 3] = bytes(int(round(c * 255)) for c in (r, g, b))
            changed += 1
    return changed


def glb_bytes(gltf, blob):
    """A .glb file from its json and binary chunk."""
    js = json.dumps(gltf, separators=(",", ":")).encode()
    js += b" " * ((4 - len(js) % 4) % 4)
    return (struct.pack("<III", 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(blob))
            + struct.pack("<II", len(js), 0x4E4F534A) + js
            + struct.pack("<II", len(blob), 0x004E4942) + bytes(blob))


# a mesh for the level builder ####################################################################


class Glb:
    """A background mesh: primitives with time of day palettes, and invisible collision meshes."""

    def __init__(self):
        self.blob = bytearray()
        self.views = []
        self.accessors = []
        self.images = {}      # data uri -> image index
        self.samplers = []
        self.textures = {}    # (image, sampler) -> texture index
        self.materials = {}   # key -> material index
        self.material_list = []

    def add(self, values, fmt, gltf_type, component, minmax=False, target=34962,
            normalized=False):
        raw = b"".join(struct.pack("<" + fmt, *v) for v in values)
        self.views.append({"buffer": 0, "byteOffset": len(self.blob), "byteLength": len(raw),
                           "target": target})
        self.blob.extend(raw + b"\0" * ((4 - len(raw) % 4) % 4))
        a = {"bufferView": len(self.views) - 1, "componentType": component,
             "count": len(values), "type": gltf_type}
        if normalized:
            a["normalized"] = True
        if minmax:
            a["min"] = [min(v[i] for v in values) for i in range(len(values[0]))]
            a["max"] = [max(v[i] for v in values) for i in range(len(values[0]))]
        self.accessors.append(a)
        return len(self.accessors) - 1

    def material(self, image, sampler, alpha, cutoff, name, extras=None):
        """extras: the rip material's, kept (its ps2_alpha_blend: an additive blend...)."""
        key = (hashlib.sha1(image.encode()).hexdigest(), json.dumps(sampler, sort_keys=True), alpha,
               cutoff, json.dumps(extras, sort_keys=True))
        if key in self.materials:
            return self.materials[key]
        if image not in self.images:
            self.images[image] = len(self.images)
        s = sampler or {"magFilter": 9729, "minFilter": 9987, "wrapS": 10497, "wrapT": 10497}
        if s not in self.samplers:
            self.samplers.append(s)
        tkey = (self.images[image], self.samplers.index(s))
        if tkey not in self.textures:
            self.textures[tkey] = len(self.textures)
        mat = {"name": name, "alphaMode": alpha,
               "pbrMetallicRoughness": {"baseColorTexture": {"index": self.textures[tkey]},
                                        "metallicFactor": 0.0}}
        if alpha == "MASK":
            mat["alphaCutoff"] = cutoff
        if alpha == "BLEND":
            mat["doubleSided"] = True
        if extras:
            mat["extras"] = extras
        self.material_list.append(mat)
        self.materials[key] = len(self.material_list) - 1
        return self.materials[key]

    def colored_primitive(self, verts, tris, material):
        """verts: (pos, nrm, uv, 32 palette bytes)"""
        palette_names = ["_SUNRISE", "_MORNING", "_NOON", "_AFTERNOON", "_SUNSET", "_TWILIGHT",
                         "_EVENING", "_GREENSUN"]
        attrs = {
            "POSITION": self.add([v[0] for v in verts], "3f", "VEC3", 5126, minmax=True),
            "NORMAL": self.add([v[1] for v in verts], "3f", "VEC3", 5126),
            "TEXCOORD_0": self.add([tuple(v[2]) for v in verts], "2f", "VEC2", 5126),
        }
        for p, name in enumerate(palette_names):
            attrs[name] = self.add([tuple(v[3][4 * p:4 * p + 4]) for v in verts], "4B", "VEC4",
                                   5121, normalized=True)
        return {"attributes": attrs,
                "indices": self.add([(i,) for i in tris], "I", "SCALAR", 5125, target=34963),
                "material": material, "mode": 4}

    def write(self, path, nodes, meshes):
        images = [None] * len(self.images)
        for uri, i in self.images.items():
            images[i] = {"uri": uri}
        textures = [None] * len(self.textures)
        for (img, smp), i in self.textures.items():
            textures[i] = {"source": img, "sampler": smp}
        gltf = {
            "asset": {"version": "2.0", "generator": GENERATOR},
            "scene": 0,
            "scenes": [{"nodes": list(range(len(nodes)))}],
            "nodes": nodes,
            "meshes": meshes,
            "materials": self.material_list,
            "textures": textures,
            "samplers": self.samplers,
            "images": images,
            "buffers": [{"byteLength": len(self.blob)}],
            "bufferViews": self.views,
            "accessors": self.accessors,
        }
        write_if_changed(path, glb_bytes(gltf, self.blob))


# a model for build-actor #########################################################################


def rebuild_model(src, path, name, keep_prims, collide=None, anims=None, anim_fps=None,
                  insert_joints=None, recolor=None, texture_dir=None, texture_out=None,
                  segments=None):
    """<name>.glb for build-actor (written to path) from a model ripped by the decompiler: the kept
    primitives (None: all) with only the vertices they use (the rip shares one buffer), its first
    animation renamed <name>-idle (the name build-actor's def-actor looks up), no collision from
    the render mesh, and invisible collision meshes (build-actor's gen-mesh makes one collide mesh
    per node, in order). collide:
      None: one box around the model,
      {"hull": y_min}: the convex hull of the model's vertices above y_min (None: all), and below
        "y_max" when given, for the models of a single joint (hull.py),
      a list of meshes, each a list of boxes (lo, hi) in the model's space, or {"hull": y_min,
        "joint": name}: the hull of that joint's vertices (its part of the model), in the joint's
        space (the game moves a collide mesh with the joint its prim names: transform index =
        joint index + 1), or {"joint_box": name}: the box around that joint's vertices, in the
        model's space.
    anims: the animations to keep instead, [(rip, animation, our name)], from rips of models with
    the same joints (a rip's joint nodes are its joints + 1): a model whose animations its game
    keeps in another model's art group.
    anim_fps: the frames per second of the kept animations, instead of the rip's (its art group's
    speed): a model whose animations its game plays at another model's frames (Jak 2's big-bopper,
    cloning Daxter's frame numbers: his are 30 per second, the hammer's rip 60).
    insert_joints: joints added to the skeleton, in order, each {"name", "after": the joint it
    follows in the skeleton, "parent", "translation", "rotation" (x y z w), "scale" (default 1)}:
    its bind pose relative to its parent. No vertex is bound to it, every animation holds it at
    that pose: a model driven by code written for a skeleton with more joints (the vertices' joint
    indices and the inverse bind matrices follow).
    recolor: a rule {"hues": [lo, hi], "rotate", "min_saturation", "textures"} or a list of them
    (degrees, lo may be negative): the texels whose hue is in the window turned by rotate degrees,
    in every texture of the model or only in those named in "textures" (a team's color: Jak 2's
    red armor in Freedom League blue). Rules apply in order. A recolored texture is renamed
    <texture>-<name> (a texture pack replaces textures by name: the variant's must not be the
    original's); when texture_dir (a texture pack's folder) holds <texture>-<name>.png, that file is
    used instead of the recolored one (a hand-retouched variant), and texture_out, when given, gets
    the texture used as <texture>-<name>.png (a folder to make a texture pack of).
    segments: {bit: [first, last]}, the mesh segments as ranges of the rip's primitives (its numbers,
    whatever keep_prims): the game hides one by its bit (setup-masks), as it swaps a vehicle's intact,
    dented and broken parts. Written as a custom property build-actor reads (primitive_segments).
    Returns (vertex count, lo, hi) of the kept vertices."""
    gltf, read = load_glb(src)
    sizes = GLTF_TYPES
    nodes = [dict(n) for n in gltf["nodes"]]
    skin = dict(gltf["skins"][0])
    skin["joints"] = list(skin["joints"])
    ibms = read(skin["inverseBindMatrices"]) if "inverseBindMatrices" in skin else None
    # the rip's joint index -> ours, and the (node, pose) of the inserted joints
    joint_map = list(range(len(skin["joints"])))
    inserted = []
    for spec in insert_joints or []:
        names = [nodes[j].get("name") for j in skin["joints"]]
        at = names.index(spec["after"]) + 1
        parent = names.index(spec["parent"])
        assert parent < at, f"{name}: joint {spec['name']} must come after its parent"
        pose = (spec["translation"], spec["rotation"], spec.get("scale", [1.0, 1.0, 1.0]))
        local = geometry.mat_from_trs(*pose)
        world = geometry.mat_mul(geometry.mat_inverse(geometry.mat_from_gltf(ibms[parent])), local)
        nodes.append({"name": spec["name"],
                      "matrix": [local[r][c] for c in range(4) for r in range(4)]})
        parent_node = nodes[skin["joints"][parent]]
        parent_node["children"] = parent_node.get("children", []) + [len(nodes) - 1]
        skin["joints"].insert(at, len(nodes) - 1)
        inv = geometry.mat_inverse(world)
        ibms.insert(at, tuple(inv[r][c] for c in range(4) for r in range(4)))
        joint_map = [j + (j >= at) for j in joint_map]
        inserted.append((len(nodes) - 1, pose))

    views, accessors = [], []
    out_blob = bytearray()

    def add(values, fmt, gltf_type, component, minmax=False, target=34962):
        raw = b"".join(struct.pack("<" + fmt, *v) for v in values)
        views.append({"buffer": 0, "byteOffset": len(out_blob), "byteLength": len(raw),
                      **({"target": target} if target else {})})
        out_blob.extend(raw + b"\0" * ((4 - len(raw) % 4) % 4))
        acc = {"bufferView": len(views) - 1, "componentType": component, "count": len(values),
               "type": gltf_type}
        if minmax:
            acc["min"] = [min(v[i] for v in values) for i in range(len(values[0]))]
            acc["max"] = [max(v[i] for v in values) for i in range(len(values[0]))]
        accessors.append(acc)
        return len(accessors) - 1

    mesh = gltf["meshes"][0]
    kept_ids = [i for i in range(len(mesh["primitives"])) if keep_prims is None or i in keep_prims]
    kept = [mesh["primitives"][i] for i in kept_ids]
    attrs = kept[0]["attributes"]
    all_idx = [read(p["indices"]) for p in kept]
    used = sorted({i[0] for idx in all_idx for i in idx})
    remap = {old: new for new, old in enumerate(used)}
    kinds = {"POSITION": ("3f", "VEC3", 5126), "NORMAL": ("3f", "VEC3", 5126),
             "TEXCOORD_0": ("2f", "VEC2", 5126), "COLOR_0": ("4f", "VEC4", 5126),
             "JOINTS_0": ("4B", "VEC4", 5121), "WEIGHTS_0": ("4f", "VEC4", 5126)}
    new_attrs = {}
    columns = {}
    for key, (fmt, typ, comp) in kinds.items():
        values = read(attrs[key])
        columns[key] = [values[i] for i in used]
        if key == "JOINTS_0" and inserted:
            columns[key] = [tuple(joint_map[j] for j in v) for v in columns[key]]
        new_attrs[key] = add(columns[key], fmt, typ, comp, minmax=key == "POSITION")
    prims = []
    for rip_id, prim, idx in zip(kept_ids, kept, all_idx):
        mask = sum(1 << int(bit) for bit, (first, last) in (segments or {}).items()
                   if first <= rip_id <= last)
        prims.append({"attributes": dict(new_attrs),
                      "indices": add([(remap[i[0]],) for i in idx], "I", "SCALAR", 5125,
                                     target=34963),
                      "material": prim["material"], "mode": 4,
                      **({"extras": {"segments": mask}} if mask else {})})

    pts = columns["POSITION"]
    lo = [min(p[i] for p in pts) for i in range(3)]
    hi = [max(p[i] for p in pts) for i in range(3)]

    def box_mesh(mesh_name, boxes):
        corners, normals, indices = [], [], []
        for b_lo, b_hi in boxes:
            base = len(corners)
            center = [(b_lo[i] + b_hi[i]) / 2 for i in range(3)]
            for p in geometry.box_corners(b_lo, b_hi):
                d = [p[i] - center[i] for i in range(3)]
                n = math.sqrt(sum(c * c for c in d)) or 1.0
                corners.append(p)
                normals.append(tuple(c / n for c in d))
            indices += [(base + i,) for a, b, c, d in geometry.BOX_QUADS
                        for i in (a, b, c, a, c, d)]
        return {"name": mesh_name, "primitives": [{
            "attributes": {"POSITION": add(corners, "3f", "VEC3", 5126, minmax=True),
                           "NORMAL": add(normals, "3f", "VEC3", 5126),
                           "COLOR_0": add([(0.5, 0.5, 0.5, 1.0)] * len(corners), "4f", "VEC4",
                                          5126)},
            "indices": add(indices, "I", "SCALAR", 5125, target=34963),
            "mode": 4}]}

    joint_names = [nodes[j].get("name") for j in skin["joints"]]

    def joint_vertices(joint):
        """The indices of the vertices mostly weighted to a joint."""
        k = joint_names.index(joint)
        return [v for v, (j, w) in enumerate(zip(columns["JOINTS_0"], columns["WEIGHTS_0"]))
                if j[max(range(4), key=lambda i: w[i])] == k]

    def joint_points(joint):
        """The vertices of a joint, in its space (its inverse bind matrix, column major,
        applied)."""
        m = ibms[joint_names.index(joint)]
        return [tuple(m[r] * p[0] + m[4 + r] * p[1] + m[8 + r] * p[2] + m[12 + r] for r in range(3))
                for p in (pts[v] for v in joint_vertices(joint))]

    def hull_mesh(mesh_name, spec):
        y_min = spec["hull"]
        y_max = spec.get("y_max")
        points = joint_points(spec["joint"]) if "joint" in spec else pts
        verts, tris = hull.hull_mesh(
            [tuple(p) for p in points
             if (y_min is None or p[1] >= y_min) and (y_max is None or p[1] <= y_max)])
        center = [sum(v[i] for v in verts) / len(verts) for i in range(3)]
        normals = []
        for v in verts:
            d = [v[i] - center[i] for i in range(3)]
            n = math.sqrt(sum(c * c for c in d)) or 1.0
            normals.append(tuple(c / n for c in d))
        return {"name": mesh_name, "primitives": [{
            "attributes": {"POSITION": add(verts, "3f", "VEC3", 5126, minmax=True),
                           "NORMAL": add(normals, "3f", "VEC3", 5126),
                           "COLOR_0": add([(0.5, 0.5, 0.5, 1.0)] * len(verts), "4f", "VEC4",
                                          5126)},
            "indices": add([(i,) for t in tris for i in t], "I", "SCALAR", 5125, target=34963),
            "mode": 4}]}

    def collide_mesh(mesh_name, spec):
        if isinstance(spec, dict) and "joint_box" in spec:
            points = [pts[v] for v in joint_vertices(spec["joint_box"])]
            return box_mesh(mesh_name, [([min(p[i] for p in points) for i in range(3)],
                                         [max(p[i] for p in points) for i in range(3)])])
        if isinstance(spec, dict):
            return hull_mesh(mesh_name, spec)
        return box_mesh(mesh_name, spec)

    if isinstance(collide, dict):
        collide_meshes = [collide_mesh(f"{name}-collide-0", collide)]
    else:
        collide_meshes = [collide_mesh(f"{name}-collide-{i}", spec)
                          for i, spec in enumerate(collide or [[(lo, hi)]])]

    def copy_anim(anim, anim_gltf, anim_read, new_name):
        # the joints' channels only: a face's blend shape weights (Daxter's) are on the mesh node,
        # which build-actor doesn't animate
        kept = [c for c in anim["channels"] if c["target"]["path"] != "weights"]
        anim = {"channels": [dict(c, sampler=i) for i, c in enumerate(kept)],
                "samplers": [anim["samplers"][c["sampler"]] for c in kept]}
        samplers = []
        for s in anim["samplers"]:
            out_acc = anim_gltf["accessors"][s["output"]]
            times = anim_read(s["input"])
            if anim_fps:
                # the rip has one key per frame: key i at frame i / anim_fps
                times = [(i / anim_fps,) for i in range(len(times))]
            samplers.append({"input": add(times, "f", "SCALAR", 5126, minmax=True, target=None),
                             "output": add(anim_read(s["output"]), "%df" % sizes[out_acc["type"]],
                                           out_acc["type"], 5126, target=None),
                             "interpolation": s.get("interpolation", "LINEAR")})
        return {"name": new_name, "channels": anim["channels"], "samplers": samplers}

    def rest_pose_anim(new_name):
        """One frame holding every joint at its bind pose, for a rip without animations: build-actor
        needs one (def-actor looks up <name>-idle). A joint's pose relative to its parent is
        IBM(parent) x inverse(IBM(joint))."""
        joints = skin["joints"]
        mats = [geometry.mat_from_gltf(m) for m in ibms]
        parent = {}
        for j, node_idx in enumerate(joints):
            for child in nodes[node_idx].get("children", []):
                if child in joints:
                    parent[joints.index(child)] = j
        time = add([(0.0,)], "f", "SCALAR", 5126, minmax=True, target=None)
        channels, samplers = [], []
        for j, node_idx in enumerate(joints):
            local = geometry.mat_inverse(mats[j])
            if j in parent:
                local = geometry.mat_mul(mats[parent[j]], local)
            trans, rot, scale = geometry.mat_decompose(local)
            for path_name, value, fmt, kind in (("translation", trans, "3f", "VEC3"),
                                                ("rotation", rot, "4f", "VEC4"),
                                                ("scale", scale, "3f", "VEC3")):
                samplers.append({"input": time,
                                 "output": add([tuple(value)], fmt, kind, 5126, target=None),
                                 "interpolation": "LINEAR"})
                channels.append({"sampler": len(samplers) - 1,
                                 "target": {"node": node_idx, "path": path_name}})
        return {"name": new_name, "channels": channels, "samplers": samplers}

    def prejoint_scale():
        """The uniform scale of the source model's prejoint, None when there is none. The rips
        leave out the animations' first two joints (align and prejoint, matrices in the game), so
        a model its prejoint scales comes out too big (Jak 2's whack-a-metal cabinet: 0.64). The
        bind pose keeps it: the bind pose of the prejoint's child (main) is then that scale times
        main's pose in the first frame of the rip's first animation."""
        joints = skin["joints"]
        if (len(joints) < 3 or "inverseBindMatrices" not in skin or not gltf.get("animations")
                or nodes[joints[1]].get("name") != "prejoint"):
            return None
        bind = geometry.mat_inverse(geometry.mat_from_gltf(ibms[2]))
        anim = gltf["animations"][0]
        pose = {"translation": (0.0, 0.0, 0.0), "rotation": (0.0, 0.0, 0.0, 1.0),
                "scale": (1.0, 1.0, 1.0)}
        for c in anim["channels"]:
            if c["target"]["node"] == joints[2] and c["target"]["path"] in pose:
                pose[c["target"]["path"]] = read(anim["samplers"][c["sampler"]]["output"])[0]
        local = geometry.mat_from_trs(pose["translation"], pose["rotation"], pose["scale"])
        ratio = geometry.mat_mul(bind, geometry.mat_inverse(local))
        s = ratio[0][0]
        expected = [[s if r == c else 0.0 for c in range(3)] + [0.0] for r in range(3)]
        if abs(s - 1.0) < 1e-3 or any(abs(ratio[r][c] - expected[r][c]) > 1e-3
                                     for r in range(3) for c in range(4)):
            return None
        return s

    if anims:
        out_anims = []
        for rip, anim_name, new_name in anims:
            anim_gltf, anim_read = load_glb(rip)
            anim = next((a for a in anim_gltf.get("animations", []) if a["name"] == anim_name), None)
            if anim is None:
                raise SystemExit(f"{name}: {rip} has no animation '{anim_name}': the rip was made "
                                 "without its animations, extract the source level again")
            out_anims.append(copy_anim(anim, anim_gltf, anim_read, new_name))
    else:
        out_anims = [copy_anim(anim, gltf, read, f"{name}-idle")
                     for anim in gltf.get("animations", [])[:1]]
        if not out_anims and "inverseBindMatrices" in skin:
            out_anims = [rest_pose_anim(f"{name}-idle")]

    # the prejoint's scale given back to every animation (build-actor makes its matrix of it)
    scale = prejoint_scale()
    if scale is not None:
        for anim in out_anims:
            anim["samplers"].append({
                "input": add([(0.0,)], "f", "SCALAR", 5126, minmax=True, target=None),
                "output": add([(scale, scale, scale)], "3f", "VEC3", 5126, target=None),
                "interpolation": "LINEAR"})
            anim["channels"].append({"sampler": len(anim["samplers"]) - 1,
                                     "target": {"node": skin["joints"][1], "path": "scale"}})

    # the inserted joints held at their bind pose in every animation
    for anim in out_anims if inserted else []:
        time = add([(0.0,)], "f", "SCALAR", 5126, minmax=True, target=None)
        for node, pose in inserted:
            for path_name, value, fmt, kind in zip(("translation", "rotation", "scale"), pose,
                                                   ("3f", "4f", "3f"), ("VEC3", "VEC4", "VEC3")):
                anim["samplers"].append({"input": time,
                                         "output": add([tuple(value)], fmt, kind, 5126, target=None),
                                         "interpolation": "LINEAR"})
                anim["channels"].append({"sampler": len(anim["samplers"]) - 1,
                                         "target": {"node": node, "path": path_name}})

    images = gltf["images"]
    rules = [recolor] if isinstance(recolor, dict) else recolor or []
    if rules:
        images = [dict(im) for im in images]
        for im in images:
            todo = [r for r in rules if "textures" not in r or im.get("name") in r["textures"]]
            if not todo:
                continue
            width, height, pixels = png_decode(base64.b64decode(im["uri"].split(",", 1)[1]))
            changed = 0
            for r in todo:
                changed += recolor_pixels(pixels, r["hues"], r["rotate"], r.get("min_saturation", 0.0))
            if changed:
                tex_name = f"{im.get('name', 'texture')}-{name}"
                packed = texture_dir and os.path.join(texture_dir, tex_name + ".png")
                if packed and os.path.isfile(packed):
                    data = open(packed, "rb").read()
                else:
                    data = png_encode(width, height, pixels)
                im["name"] = tex_name
                im["uri"] = "data:image/png;base64," + base64.b64encode(data).decode()
                if texture_out:
                    write_if_changed(os.path.join(texture_out, tex_name + ".png"), data)

    if "inverseBindMatrices" in skin:
        skin["inverseBindMatrices"] = add(ibms, "16f", "MAT4", 5126, target=None)
    mesh_node = next(i for i, n in enumerate(nodes) if "mesh" in n)
    nodes[mesh_node]["name"] = f"{name}-lod0"
    nodes[mesh_node]["extras"] = {"set_collision": 1, "ignore": 1}
    scene_nodes = list(gltf["scenes"][gltf.get("scene", 0)]["nodes"])
    for i, collide_mesh_json in enumerate(collide_meshes):
        nodes.append({"name": collide_mesh_json["name"], "mesh": 1 + i,
                      "extras": {"set_invisible": 1}})
        scene_nodes.append(len(nodes) - 1)
    out = {
        "asset": {"version": "2.0", "generator": GENERATOR},
        "scene": 0,
        "scenes": [{"nodes": scene_nodes}],
        "nodes": nodes,
        "meshes": [{"name": f"{name}-lod0", "primitives": prims}] + collide_meshes,
        "skins": [skin],
        "animations": out_anims,
        "materials": gltf["materials"],
        "textures": gltf["textures"],
        "samplers": gltf.get("samplers", []),
        "images": images,
        "buffers": [{"byteLength": len(out_blob)}],
        "bufferViews": views,
        "accessors": accessors,
    }
    write_if_changed(path, glb_bytes(out, out_blob))
    return len(used), [round(v, 2) for v in lo], [round(v, 2) for v in hi]


if __name__ == "__main__":
    # PNG and recolor self-check (python -m level_port.common.glb, from scripts/): a red, a brown
    # and a grey texel; only the red one turns blue
    px = bytearray([255, 0, 0, 255, 120, 70, 30, 255, 128, 128, 128, 255, 0, 0, 0, 0])
    w, h, back = png_decode(png_encode(2, 2, px))
    assert (w, h, back) == (2, 2, px), back
    assert recolor_pixels(back, [-8, 8], 217, 0.3) == 1 and back[4:] == px[4:], back
    assert round(colorsys.rgb_to_hsv(*(c / 255 for c in back[:3]))[0] * 360) == 217, back
    print("ok")
