from flask import Flask, render_template, request, redirect, url_for, session, flash
from datetime import timedelta

app = Flask(__name__)

app.secret_key = 'Qualquerchave'
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(minutes=5) 

usuario = "Marlécia"
senha = "marlecia123"

@app.route('/')
def inicio():
    if 'usuarioLogado' in session:
        return redirect(url_for('painel'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        usuarioDigitado = request.form.get('usuario')
        senhaDigitada = request.form.get('senha')
        
        if usuarioDigitado == usuario and senhaDigitada == senha:
            session.permanent = True 
            session['usuarioLogado'] = usuarioDigitado
            flash('Login realizado com sucesso!', 'success')
            return redirect(url_for('painel'))
        else:
            flash('Usuário ou senha incorretos.', 'error')
            
    return render_template('login.html')

@app.route('/painel')
def painel():
    if 'usuarioLogado' not in session:
        flash('Por favor, faça login primeiro.', 'error')
        return redirect(url_for('login'))
        
    return render_template('dashboard.html', usuario=session['usuarioLogado'])

@app.route('/sair')
def sair():
    session.pop('usuarioLogado', None)
    flash('Você saiu do sistema.', 'info')
    return redirect(url_for('login'))

app.run(debug=True)
