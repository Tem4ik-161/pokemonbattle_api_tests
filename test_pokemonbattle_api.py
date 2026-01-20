import requests
import pytest

from http import HTTPStatus

BASE_URL = 'https://api.pokemonbattle.ru/v2'
TRAINER_TOKEN = {"trainer_token": "6f1cbc7e6f3af5fefc1108db3efc9e5b"}

@pytest.fixture(scope="session")
def session():
    s = requests.Session()
    s.headers.update({'Content-Type': 'application/json'})
    yield s
    s.close()

class TestTrainer:

    def test__trainers__receiving_by_city(self, session):
        """Ищем тренера по городу"""
        response = session.get(
            BASE_URL + "/trainers?city=Москва")
        assert response.status_code == HTTPStatus.OK
        body = response.json()
        data = body['data']
        for city in data:
            city = city['city']
            assert city == "Москва"

    def test__trainers__receiving_by_ID(self, session):
        """Поиск тренера по ID"""
        response = session.get(
            BASE_URL + "/trainers/50711")
        assert response.status_code == HTTPStatus.OK
        body = response.json()
        assert body['id'] == "50711"

    def test__trainers__receiving_by_city_and_desc_level(self, session):
        """Проверка сортировки по убыванию и города тренера"""
        response = session.get(
            BASE_URL + "/trainers?city=Москва&sort=desc_level")
        assert response.status_code == HTTPStatus.OK
        body = response.json()
        data = body['data']
        all_levels = []
        for levels in data:
            levels = levels['level']
            all_levels.append(levels)
        assert all_levels == sorted(all_levels, reverse=True)
        for city in data:
            city = city['city']
            assert city == "Москва"

class TestPokemons:
    """Тесты эндпоинтов Pokemons"""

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
                    headers = TRAINER_TOKEN,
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


    def test__pokemons__create_pokemon(self, session):
        """Создать покемона"""
        response = session.post(
            BASE_URL + "/pokemons",
            headers = TRAINER_TOKEN,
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
            headers = TRAINER_TOKEN,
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
