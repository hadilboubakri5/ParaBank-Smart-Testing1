# Authentification
Responsable : Boumaiza Asma

Bilan du 7 décembre 2026, selon les résultats transmis.

| ID | Scénario | Manuel | Auto | Preuve automatique |
|---|---|---|---|---|
| TC-LOGIN-01 | Identifiants invalides | PASS | PASS | auth_login_invalid_final.png |
| TC-LOGIN-02 | Identifiants valides | FAIL | FAIL | auth_login_valid_final.png |
| TC-11 | Connexion vide | PASS | PASS | auth_login_empty_final.png |
| TC-LOGOUT-01 | Déconnexion | PASS | BLOCKED | auth_logout_final.png |

Les captures fournies proviennent du ZIP source ; les tests n’ont pas été réexécutés. Les cinq transferts sont bloqués par la préparation de session ; la règle du même compte reste à confirmer.
