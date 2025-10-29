from flask import Flask, render_template, request, url_for, redirect
import json

app = Flask(__name__)

def leer_datos():
    try:
        with open("dispositivos.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []
def guardar_datos(registros):
    with open("dispositivos.json", "w", encoding="utf-8") as f:
        json.dump(registros, f, ensure_ascii=False, indent=2)


def agregar_datos(datos):
    registros = leer_datos()
    registros.append(datos)
    guardar_datos(registros)


@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/agregra_dispositivos', methods=['POST', 'GET'])
def agregar_dispositivos():
    if request.method == 'POST':
        datos = {
            "id" : request.form.get('id').strip(),
            "nombre" : request.form.get('nombre').strip(),
            "descripcion" : request.form.get('descripcion').strip(),
            "ip" : request.form.get('ip').strip(),
            "mac" : request.form.get('mac').strip(),
            "ubicacion" : request.form.get('ubicacion').strip(),
            "tipo" : request.form.get('tipo').strip(),
            "otros" : request.form.get('otros').strip()
        }
        ver_dis = leer_datos()
        id = request.form.get('id').strip()
        repetido = False
        for lineas in ver_dis:
            if  lineas.get('id') == id:
                repetido = True
                break
        if not repetido:
            agregar_datos(datos)
            return redirect(url_for('ver_dispositivo'))
        else:
            return 'error'
    return render_template("form_dispositivos.html")

@app.route('/ver_dispositivo')
def ver_dispositivo():
    ver_dispositivo = leer_datos()
    return render_template('ver_dispositivo.html', data=ver_dispositivo)

@app.route('/modificar_dispositivo', methods=['GET', 'POST'])
def modificar_dispositivo():
    ver_dispositivo = leer_datos()

    return render_template('modificar.html', data=ver_dispositivo)
