def test_lot_valide_math(client):
    response = client.post("/lot", json={"operation": "factorielle", "valeurs": [3, 5]})
    assert response.status_code == 200
    assert response.get_json()["resultat"][0]["resultat"] == 6
    assert response.get_json()["resultat"][1]["resultat"] == 120


def test_lot_valeur_invalide_n_interrompt_pas(client):
    response = client.post("/lot", json={"operation": "factorielle", "valeurs": [3, -1, 5]})
    items = response.get_json()["resultat"]
    assert response.status_code == 200
    assert [item["resultat"] for item in items] == [6, None, 120]
    assert items[1]["erreur"]


def test_lot_operation_inconnue(client):
    response = client.post("/lot", json={"operation": "unknown", "valeurs": [1]})
    assert response.status_code == 400
    assert response.get_json()["resultat"] is None


def test_lot_operations_quatre_modules(client):
    cases = [
        ("factorielle", [4], 24),
        ("celsius_fahrenheit", [0], 32.0),
        ("inverser", ["abc"], "cba"),
        ("email_valide", ["test@example.com"], {"email": "test@example.com", "valide": True}),
    ]
    for operation, valeurs, expected in cases:
        response = client.post("/lot", json={"operation": operation, "valeurs": valeurs})
        assert response.status_code == 200
        assert response.get_json()["resultat"][0]["resultat"] == expected


def test_lot_corps_invalide(client):
    response = client.post("/lot", json={"operation": "factorielle", "valeurs": "not a list"})
    assert response.status_code == 400
    assert response.get_json()["version"] == "1.1.0"


def test_lot_json_mal_forme(client):
    response = client.post("/lot", data='{"operation":', content_type="application/json")
    assert response.status_code == 400
    body = response.get_json()
    assert body["resultat"] is None
    assert body["erreur"]


def test_lot_erreurs_individuelles_dans_texte_et_conversion(client):
    cases = [
        ("inverser", ["ok", "   "]),
        ("celsius_fahrenheit", [0, "not-a-number"]),
    ]
    for operation, valeurs in cases:
        response = client.post("/lot", json={"operation": operation, "valeurs": valeurs})
        assert response.status_code == 200
        items = response.get_json()["resultat"]
        assert items[0]["erreur"] is None
        assert items[1]["resultat"] is None
        assert items[1]["erreur"]
