from flask import Flask, render_template, request, redirect

app = Flask(__name__)

reviews = []

@app.route('/')
def home():
    return render_template('index.html', reviews=reviews)

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name')
    product = request.form.get('product')
    stars = request.form.get('stars')
    review = request.form.get('review')
    
    if name and product and stars and review:
        reviews.append({'name': name, 'product': product, 'stars': int(stars), 'review': review})
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)