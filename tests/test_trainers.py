import pytest
import requests
from config.api_config import BASE_URL, TRAINERS
from http import HTTPStatus


class TestTrainer:
    @pytest.mark.positive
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

    @pytest.mark.positive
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
            BASE_URL + TRAINERS + "?city=Москва&sort=desc_level")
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

class TestTrainerFailed:
    @pytest.mark.skip("Известная ошибка")
    @pytest.mark.negative
    def test__trainers__receiving_by_city(self, session):
        """Ищем тренера по городу"""
        response = session.get(
            BASE_URL + TRAINERS + "?city=Москва")
        assert response.status_code == HTTPStatus.OK
        body = response.json()
        data = body['data']
        for city in data:
            city = city['city']
            assert city == "Москвааа"