# Transfert de fonds
Responsable : Kbayer Feres

Bilan du 7 décembre 2026, selon les résultats transmis.

| ID | Scénario | Manuel | Auto | Preuve automatique |
|---|---|---|---|---|
| TC-TRANSFER-01 | Montant valide | PASS | BLOCKED | transfer_login_blocked.png |
| TC-TRANSFER-02 | Montant vide | FAIL | BLOCKED | transfer_login_blocked.png |
| TC-TRANSFER-03 | Montant non numérique | FAIL | BLOCKED | transfer_login_blocked.png |
| TC-TRANSFER-04 | Montant négatif | FAIL | BLOCKED | transfer_login_blocked.png |
| TC-TRANSFER-05 | Même compte (règle à confirmer) | FAIL | BLOCKED | transfer_login_blocked.png |

Les captures fournies proviennent du ZIP source ; les tests n’ont pas été réexécutés. Les cinq transferts sont bloqués par la préparation de session ; la règle du même compte reste à confirmer.
