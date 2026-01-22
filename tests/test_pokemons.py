from http import HTTPStatus
import pytest
from config.api_config import BASE_URL


class TestPokemons:
    """Тесты эндпоинтов Pokemons"""

    @pytest.mark.positive
    def test__pokemons__knockout_all(self, session):
        """Запрос всех покемонов тренера"""
        response = session.get(
            BASE_URL + "/pokemons?trainer_id=50711&per_page=60")
        assert response.status_code == HTTPStatus.OK
        body = response.json()
        data1 = body['data']
        for pokemon in data1:
            status = pokemon['status']
            id_pok = pokemon['id']
            if status == 0:
                continue
            if status == 1:
                """Если покемон жив то отправляем его в нокаут"""
                response = session.post(
                    BASE_URL + "/pokemons/knockout",
                    json = {
                        "pokemon_id": id_pok,
                    })
                assert response.status_code == HTTPStatus.OK
        response = session.get(
            BASE_URL + "/pokemons?trainer_id=50711&per_page=60")
        assert response.status_code == HTTPStatus.OK
        body = response.json()
        data2 = body['data']
        for pokemons in data2:
            status = pokemons['status']
            assert  status == 0

    @pytest.mark.positive
    def test__pokemons__create_pokemon(self, session):
        """Создать покемона"""
        response = session.post(
            BASE_URL + "/pokemons",
            json = {
                  "name": "JIuka4yy1",
                  "photo_id": -1
            })
        assert response.status_code == HTTPStatus.CREATED
        body = response.json()
        id_pokemon = body['id']
        """меняем имя"""
        response = session.patch(
            BASE_URL + "/pokemons",
            json = {
                "pokemon_id": id_pokemon,
                "name": "Pika",
            })
        assert response.status_code == HTTPStatus.OK
        body = response.json()
        info = body['message']
        assert info == "Информация о покемоне обновлена"
        """Проверка смены имени"""
        response = session.get(
            BASE_URL + "/pokemons/" + id_pokemon)
        assert response.status_code == HTTPStatus.OK
        body = response.json()
        name = body['name']
        assert name == "Pika"

class TestFail:
    @pytest.mark.negative
    def test__pokemons__create_pokemon_fail_token(self, session):
        """Создать покемона с неверным токеном"""
        response = session.post(
            BASE_URL + "/pokemons",
            headers = {"trainer_token": "aaa"},
            json = {
                  "name": "JIuka4yy1",
                  "photo_id": -1
            })
        assert response.status_code == HTTPStatus.UNAUTHORIZED