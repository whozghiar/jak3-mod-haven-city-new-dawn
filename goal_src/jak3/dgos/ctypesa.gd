("CTYPESA.DGO"
 ("tpage-957.go"
  ;; og:jak2-haven-city added: the war mode's Krimzon Guards and troop transports (build-actor, the
  ;; level port's models; their meshes in hj2-war.fr3); og:praxis-kg-invasion added: the invasion's
  ;; Krimzon Guards; and Breath of Peace's Hellcat and guard bike (build-actor,
  ;; scripts/modding/mod_models.py; their meshes in ctypesa.fr3: run `task extract` after changing
  ;; models.jsonc). Art groups by decreasing size: in this borrow level each DGO buffer
  ;; shrinks to the object it held + 2 KB once the first art group logs in, so the object two
  ;; slots later must fit in it (seen by the Battlefront mod). About 2.6 MB in all, under the
  ;; borrow slot's 4.2 MB on PC (borrow-size #x1a4 KB x BORROW_MULT 10, level.gc).
  "pki-kg-yellow-gl-ag.go"      ;; 303072, added
  "pki-kg-yellow-ag.go"         ;; 303072, added
  "pki-kg-red-gl-ag.go"         ;; 303072, added
  "pki-kg-red-ag.go"            ;; 303072, added
  "crimson-guard-ag.go"         ;; 288976
  "hj2-kg-yellow-gl-ag.go"      ;; 255856, added
  "hj2-kg-yellow-ag.go"         ;; 255744, added
  "hj2-kg-red-gl-ag.go"         ;; 255744, added
  "hj2-kg-red-ag.go"            ;; 255456, added
  "shield-sphere-explode-ag.go" ;; 7520
  "hj2-transport-ag.go"         ;; 6432, added
  "hj2-transport-blue-ag.go"    ;; 6432, added
  "shield-sphere-distort-ag.go" ;; 5680
  "bop-hellcat-blue-ag.go"      ;; 3360, added (Breath of Peace)
  "bop-hellcat-red-ag.go"       ;; 3360, added (Breath of Peace, Praxis invasion)
  "shield-sphere-ag.go"         ;; 3168
  "bop-guard-bike-blue-ag.go"   ;; 2640, added (Breath of Peace)
  "bop-guard-bike-red-ag.go"    ;; 2640, added (Breath of Peace, Praxis invasion)
  "ctypesa.go"
 ))
