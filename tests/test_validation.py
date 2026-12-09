URL_EMAIL = "/validation/email_valide"
URL_TELEPHONE = "/validation/telephone_fr"


# --- email_valide : cas normal ---
def test_email_valide_format_correct(client):
    response = client.get(f"{URL_EMAIL}?email=test@mail.com")

    assert response.status_code == 200
    assert response.get_json()["resultat"] == {"email": "test@mail.com", "valide": True}


# --- email_valide : cas limites ---
def test_email_valide_sans_arobase(client):
    response = client.get(f"{URL_EMAIL}?email=testmail.com")

    assert response.status_code == 200
    assert response.get_json()["resultat"]["valide"] is False


def test_email_valide_sans_domaine(client):
    response = client.get(f"{URL_EMAIL}?email=toto@")

    assert response.status_code == 200
    assert response.get_json()["resultat"]["valide"] is False


def test_email_valide_espaces_autour(client):
    response = client.get(f"{URL_EMAIL}?email=%20test@mail.com%20")

    assert response.status_code == 200
    assert response.get_json()["resultat"] == {"email": "test@mail.com", "valide": True}


# --- email_valide : cas d'erreur ---
def test_email_valide_sans_parametre(client):
    response = client.get(URL_EMAIL)

    assert response.status_code == 400
    assert response.get_json()["erreur"] == "Le paramètre 'email' est requis"
    assert response.get_json()["resultat"] is None
    assert response.get_json()["version"] == "1.1.0"


def test_email_valide_parametre_vide(client):
    response = client.get(f"{URL_EMAIL}?email=%20%20")

    assert response.status_code == 400
    assert response.get_json()["erreur"] == "Le paramètre 'email' est requis"


# --- telephone_fr : cas normal ---
def test_telephone_fr_format_correct(client):
    response = client.get(f"{URL_TELEPHONE}?numero=0612345678")

    assert response.status_code == 200
    assert response.get_json()["resultat"] == {"numero": "0612345678", "valide": True}


# --- telephone_fr : cas limites ---
def test_telephone_fr_avec_espaces(client):
    response = client.get(f"{URL_TELEPHONE}?numero=06%2012%2034%2056%2078")

    assert response.status_code == 200
    assert response.get_json()["resultat"]["valide"] is True


def test_telephone_fr_indicatif_international(client):
    response = client.get(f"{URL_TELEPHONE}?numero=%2B33612345678")

    assert response.status_code == 200
    assert response.get_json()["resultat"]["valide"] is True


# --- telephone_fr : cas d'erreur ---
def test_telephone_fr_sans_parametre(client):
    response = client.get(URL_TELEPHONE)

    assert response.status_code == 400
    assert response.get_json()["erreur"] == "Le paramètre 'numero' est requis"
    assert response.get_json()["resultat"] is None


def test_telephone_fr_parametre_vide(client):
    response = client.get(f"{URL_TELEPHONE}?numero=%20%20")

    assert response.status_code == 400
    assert response.get_json()["erreur"] == "Le paramètre 'numero' est requis"