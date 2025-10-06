from flask import Blueprint, render_template, request, current_app, jsonify

bp = Blueprint('site', __name__)

@bp.route('/')
def home():
    return render_template('home.html', page='home')

@bp.route('/services')
def services():
    return render_template('services.html', page='services')

@bp.route('/air-technology')
def airtech():
    return render_template('airtech.html', page='airtech')

@bp.route('/material-handling')
def material():
    return render_template('material.html', page='material')

@bp.route('/about')
def about():
    return render_template('about.html', page='about')

@bp.route('/contact', methods=['GET'])
def contact():
    mode = current_app.config.get('CONTACT_FORM_MODE', 'local')
    return render_template('contact.html', page='contact', mode=mode)

@bp.route('/contact', methods=['POST'])
def contact_submit():
    mode = current_app.config.get('CONTACT_FORM_MODE', 'local')
    if mode == 'formspree':
        # Front-end should post directly to Formspree; this route is unused
        return jsonify({'status': 'error', 'message': 'Formspree mode enabled; post to Formspree endpoint directly.'}), 400

    # Local mode: simulate email handling (store/log payload)
    payload = {
        "name": request.form.get('name'),
        "company": request.form.get('company'),
        "email": request.form.get('email'),
        "phone": request.form.get('phone'),
        "service": request.form.get('service'),
        "message": request.form.get('message')
    }
    # Here you could add SMTP send or DB save; for demo, just print
    print("New enquiry:", payload, flush=True)
    return jsonify({'status': 'ok', 'message': 'Thanks! Your message has been received.'})
