from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

# ============================================
# ИМИТИРОВАННЫЕ API-ИСТОЧНИКИ ДАННЫХ
# ============================================

def get_sales_data():
    """
    Источник А (продажи)
    Возвращает данные о продажах товаров за неделю
    """
    # Статические данные, но можно добавить динамику
    sales = [
        {"product_id": 1, "name": "Ноутбук", "sales": 120},
        {"product_id": 2, "name": "Мышь", "sales": 450},
        {"product_id": 3, "name": "Клавиатура", "sales": 210},
        {"product_id": 4, "name": "Монитор", "sales": 85},
        {"product_id": 5, "name": "Наушники", "sales": 320},
        {"product_id": 6, "name": "Веб-камера", "sales": 95},
        {"product_id": 7, "name": "Микрофон", "sales": 150},
        {"product_id": 8, "name": "Коврик для мыши", "sales": 280}
    ]
    
    # Добавляем случайную вариативность при каждом запросе
    for item in sales:
        # Имитация изменения продаж в реальном времени
        variation = random.randint(-5, 15)
        item["sales"] = max(0, item["sales"] + variation)
    
    return sales


def get_reviews_data():
    """
    Источник Б (отзывы)
    Возвращает рейтинг и количество отзывов
    """
    reviews = [
        {"product_id": 1, "rating": 4.5, "reviews_count": 89},
        {"product_id": 2, "rating": 3.2, "reviews_count": 234},
        {"product_id": 3, "rating": 4.8, "reviews_count": 67},
        {"product_id": 4, "rating": 4.2, "reviews_count": 45},
        {"product_id": 5, "rating": 4.6, "reviews_count": 178},
        {"product_id": 6, "rating": 3.9, "reviews_count": 34},
        {"product_id": 7, "rating": 4.3, "reviews_count": 92},
        {"product_id": 8, "rating": 2.8, "reviews_count": 56}
    ]
    
    # Добавляем случайную вариативность рейтинга
    for item in reviews:
        variation = random.uniform(-0.3, 0.3)
        item["rating"] = round(max(1.0, min(5.0, item["rating"] + variation)), 1)
        # Имитация роста отзывов
        review_growth = random.randint(0, 5)
        item["reviews_count"] = item["reviews_count"] + review_growth
    
    return reviews


def merge_data():
    """
    Объединяет данные из двух источников по product_id
    """
    sales_data = get_sales_data()
    reviews_data = get_reviews_data()
    
    # Создаём словарь для быстрого поиска по product_id
    reviews_dict = {item["product_id"]: item for item in reviews_data}
    
    # Объединяем данные
    merged = []
    for sale in sales_data:
        product_id = sale["product_id"]
        review = reviews_dict.get(product_id, {})
        
        merged_item = {
            "id": product_id,
            "name": sale["name"],
            "sales": sale["sales"],
            "rating": review.get("rating", 0),
            "reviews": review.get("reviews_count", 0)
        }
        merged.append(merged_item)
    
    return merged


# ============================================
# API ЭНДПОИНТЫ ДЛЯ ФРОНТЕНДА
# ============================================

@app.route('/')
def index():
    """Главная страница - дашборд"""
    return render_template('index.html')


@app.route('/api/sales')
def api_sales():
    """Эндпоинт для получения данных о продажах (имитация источника А)"""
    return jsonify(get_sales_data())


@app.route('/api/reviews')
def api_reviews():
    """Эндпоинт для получения данных об отзывах (имитация источника Б)"""
    return jsonify(get_reviews_data())


@app.route('/api/dashboard')
def api_dashboard():
    """
    Главный эндпоинт: возвращает объединённые данные
    """
    data = merge_data()
    
    # Параметры фильтрации и сортировки
    min_rating = request.args.get('min_rating', type=float, default=0)
    sort_by = request.args.get('sort_by', default='sales')
    sort_order = request.args.get('sort_order', default='desc')
    
    # Фильтрация по рейтингу
    filtered_data = [item for item in data if item['rating'] >= min_rating]
    
    # Сортировка
    reverse = (sort_order == 'desc')
    filtered_data.sort(key=lambda x: x.get(sort_by, 0), reverse=reverse)
    
    return jsonify({
        'data': filtered_data,
        'total_products': len(filtered_data),
        'filters_applied': {
            'min_rating': min_rating,
            'sort_by': sort_by,
            'sort_order': sort_order
        }
    })


@app.route('/api/refresh', methods=['POST'])
def refresh():
    """
    Принудительное обновление данных
    """
    data = merge_data()
    return jsonify({
        'success': True,
        'message': 'Данные обновлены',
        'data': data
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)