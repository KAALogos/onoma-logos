# Audyt normatywny — imiona (0.10.0, 08.12.2026)

Bank: `data/import/IM_imiona_GPT_2026-12-08.csv` (GPT, 160 rekordów), reguły `IM_reguly_GPT_2026-12-08.csv`. Import: `tools/migracja_im.py`.

## Weryfikacja
- Wszystkie formy przechodzą test regularności względem typu (`tests/test_dane.py`): im_m_e, im_m_u, im_m_mobile, im_m_y, im_m_a, im_f_a, im_f_ia, im_f_dim.
- NCK (sprawdzone 08.12.2026): Jacques — Jacques’a, Jacques’owi, o Jacques’u, z Jakiem (SO PWN; z Jacques’em tolerowane w praktyce wydawniczej); George — George’a, z George’em, o George’u; Georges — Georges’a, z Georges’em, o Georges’u.
- Poradnia UW: Mokosz — wołacz Mokoszy; Bruno, Hugo, Iwo, Otto — norma wzorcowa z -n- (Brunona), krótsza odmiana (Bruna) jako wariant.
- Apostrof prosty z banku zamieniony na typograficzny (’).

## Poza oceną
- Pierre — miejscownik (o Pierze / o Pierrze) bez potwierdzenia w źródle; w indeksie.

## Do decyzji
- Maja, Kaja: wołacz Maju (wzorcowy w banku), Majo jako wariant.
