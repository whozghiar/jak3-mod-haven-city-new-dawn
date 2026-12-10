("CTYPESA.DGO"
 ("tpage-957.go"
  ;; og:haven-city-breath-of-peace added: the Hellcat's texture pages (home: CTYCARC, never loaded
  ;; by the city)
  "tpage-950.go"
  "tpage-951.go"
  ;; og:jak2-haven-city added: the war mode's Krimzon Guards and troop transports (build-actor, the
  ;; level port's models; their meshes in hj2-war.fr3); og:praxis-kg-invasion added: the invasion's
  ;; Krimzon Guards (build-actor, scripts/modding/mod_models.py; their meshes in ctypesa.fr3); and
  ;; Breath of Peace's Freedom League Hellcat (its merc geometry reaches ctypesa.fr3 through
  ;; "extra_art_groups_by_dgo", decompiler/config/jak3/jak3_config.jsonc: run `task extract` after
  ;; changing this list). Art groups by decreasing size: in this borrow level each DGO buffer
  ;; shrinks to the object it held + 2 KB once the first art group logs in, so the object two
  ;; slots later must fit in it (seen by the Battlefront mod). About 2.7 MB in all, under the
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
  "hellcat-ag.go"               ;; 141856, added (Breath of Peace)
  "shield-sphere-explode-ag.go" ;; 7520
  "hj2-transport-ag.go"         ;; 6432, added
  "hj2-transport-blue-ag.go"    ;; 6432, added
  "shield-sphere-distort-ag.go" ;; 5680
  "shield-sphere-ag.go"         ;; 3168
  "ctypesa.go"
 ))
