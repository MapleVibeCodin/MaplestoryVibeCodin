# Level 48 damage formula cross-check — 2026-11-30

User text (verbatim): run 3 different sites damage calculator for my stats.

Anonymized screenshot transcription: level 48 Assassin STR4 DEX40 INT4 LUK238 displayed attack 347–427 accuracy107 crit rate12% crit damage136%; Lucky Seven20 Claw Mastery20 Critical Throw10 Claw Booster10. Raw screenshots and character identifier withheld.

Sources actually read: https://meowdb.com/msclassic/guides/explaining-the-damage-formula ; https://meowdb.com/msclassic/skills/thief/lucky-seven ; https://planet-helper.com/gmsclassic/guide/formulas/ ; https://planet-helper.com/gmsclassic/utility/damage/ ; https://maplequesttracker.com/calculator/ . Published formulas evaluated, not interactive forms submitted. MapleQuest fixed mastery implementation not independently verified. Main at start of archival 3c3308b44bf0441e87954e0dd68cd646df716cac; branch 3c3308b44bf0441e87954e0dd68cd646df716cac.

Assumption: standard claw projectile stat window, mastery factor .77, secondary STR+DEX=44, attack power term AP/50. Reverse solve WATK51 AP50; min 51*(.8+(238*.77*2.5+44)/100+1)=347.8965; max 51*(1+(238*2.5+44)/100+1)=427.89. Both truncate to shown range. WATK and AP inferred, not directly observed. Lucky Seven 140%, fixed mastery .5, multiplier3.0. Raw min 414.834 max684.012 per star; mean549.423; expected two-star mean with crits = 1098.846*(1+.12*.36)=1146.316 approximately. Truncated endpoints normal 414–684, critical 564–930, two normal 828–1368, one critical 978–1614, both critical 1128–1860. No monster defense, misses or level penalty in raw values. No gameplay tests. Three sites use largely shared community formula; not three independent empirical validations.

Important correction to earlier new-species shortlist: Iron Hog has PDEF500, HP572, so damage is one sixth, not a high-volume one-cast target for this build. Source https://meowdb.com/msclassic/monsters/24 . Fire Boar HP842 PDEF10 (https://meowdb.com/msclassic/monsters/30), normal two-star range about 754–1242 before integer rounding; Iron Hog 138–228. Do not rank based on HP alone.

Archival scope: user text exact, extracted stats and calculations preserved, prior assistant prose not fully archived verbatim; screenshots, character identifier, rendered chart/citations and final response excluded. This is a supplemental research record, not a verbatim full exchange. No prior files overwritten; no full repository recovery repeated in this turn.
