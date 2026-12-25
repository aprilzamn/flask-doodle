from datetime import datetime
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

menu_items = {
    1: {
        'id': 1,
        'name': 'Margherita Pizza',
        'price': 12.99,
        'description': 'Classic tomato sauce, fresh mozzarella, and basil.',
    },
    2: {
        'id': 2,
        'name': 'Caesar Salad',
        'price': 8.50,
        'description': 'Crisp romaine lettuce, croutons, parmesan, and Caesar dressing.',
    },
    3: {
        'id': 3,
        'name': 'Spaghetti Carbonara',
        'price': 14.00,
        'description': 'Pasta with crispy pancetta, egg, parmesan, and black pepper.',
    },
}


@app.route('/')
def index():
  restaurant_name = "John's Bistro"
  time = datetime.now()
  return render_template(
      'index.html',
      restaurant_name=restaurant_name,
      time=time,
      menu_items=menu_items.values(),
  )


@app.route('/menu/<int:id>/')
def show_menu_item(id):
  menu_item = menu_items[int(id)]
  return render_template(
      'menu_item.html',
      id=menu_item['id'],
      name=menu_item['name'],
      price=menu_item['price'],
      description=menu_item['description'],
  )


def new_menu_item(name, price, description):
  new_id = max(menu_items.keys()) + 1
  return {
      'id': new_id,
      'name': name,
      'price': float(price),
      'description': description,
  }


@app.route('/menu/create/', methods=['POST'])
def create_menu_item():
  item = new_menu_item(
      request.form['name'], request.form['price'], request.form['description']
  )
  menu_items[item['id']] = item
  return redirect(url_for('index'))