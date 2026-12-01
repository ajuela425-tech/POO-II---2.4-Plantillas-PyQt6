# Plantilla base · PyQt6 · POO II · TEC Azuay
# Copie este archivo para los retos o para un ejercicio nuevo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QTableWidget,
                             QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Mi ventana")
ventana.resize(800, 600)
contenedor = QWidget()
columna = QVBoxLayout()
fila= QHBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree los componentes
# 2. Agréguelos a la columna (addWidget) o meta otros layouts (addLayout)
# 3. Escriba las funciones y conéctelas con clicked.connect(funcion)

#columna.addWidget(QLabel("Hola"))
#fila=QHBoxLayout()
#fila.addWidget(QPushButton("POO II"))
#fila.addWidget(QPushButton("BD II"))
#fila.addWidget(QPushButton("Estadistica"))
#formulario=QFormLayout()
#formulario.addRow(QLabel("Nombre:"), QLineEdit())
#formulario.addRow(QLabel("Apellido:"), QLineEdit())
#columna.addLayout(fila)
#columna.addLayout(formulario)



lbl_titulo=QLabel("Sistema de registro de personas")
columna.addWidget(lbl_titulo)
formulario=QFormLayout()
txt_nombre=QLineEdit()
txt_apellido=QLineEdit()
txt_cedula=QLineEdit()
txt_celular=QLineEdit()
txt_direccion=QTextEdit()
txt_direccion.setPlaceholderText("Ingrese su direccion")
txt_direccion.setFixedHeight(100)
btn_guardar= QPushButton("Guardar")
btn_limpiar= QPushButton("Limpiar")
cbx_estado_civil=QComboBox()
cbx_estado_civil.addItems(["     ","Soltero", "Casado", "Divorciado", "Viudo"])
rb_masculino=QRadioButton("Masculino")
rb_femenino=QRadioButton("Femenino")
chebx_terminos=QCheckBox("Acepta terminos y condiciones")
lgenero=QHBoxLayout()
lgenero.addWidget(rb_masculino)
lgenero.addWidget(rb_femenino)
tabla=QTableWidget(0, 8)
tabla.setHorizontalHeaderLabels(["Nombre", "Apellido", "Cedula", "Celular", "Direccion", "Estado Civil", "Genero", "Terminos"])

def guardar():
    nombre=txt_nombre.text()
    apellido=txt_apellido.text()    
    cedula=txt_cedula.text()    
    celular=txt_celular.text()
    direccion=txt_direccion.toPlainText()
    estado_civil=cbx_estado_civil.currentText()
    fila=tabla.rowCount()
    tabla.insertRow(fila)
    tabla.setItem(fila, 0, QTableWidgetItem(nombre))
    tabla.setItem(fila, 1, QTableWidgetItem(apellido))
    tabla.setItem(fila, 2, QTableWidgetItem(cedula))
    tabla.setItem(fila, 3, QTableWidgetItem(celular))
    tabla.setItem(fila, 4, QTableWidgetItem(direccion))
    tabla.setItem(fila, 5, QTableWidgetItem(estado_civil))
    tabla.setItem(fila, 6, QTableWidgetItem("Masculino" if rb_masculino.isChecked() else "Femenino"))
    tabla.setItem(fila, 7, QTableWidgetItem("Acepta terminos y condiciones" if chebx_terminos.isChecked() else "No acepta terminos y condiciones"))
    genero=""
    if rb_masculino.isChecked():
        genero="Masculino"
    elif rb_femenino.isChecked():
        genero="Femenino"
    print(genero)
    terminos=""
    if chebx_terminos.isChecked():
        terminos="Acepta terminos y condiciones"
    else:
        terminos="No acepta terminos y condiciones"
    print(terminos)
    QMessageBox.information(ventana, "Informacion", "El usuaio guardo los datos")
btn_guardar.clicked.connect(guardar)

def limpiar():
    txt_nombre.clear()
    txt_apellido.clear()
    txt_cedula.clear()
    txt_celular.clear()
    txt_direccion.clear()
    cbx_estado_civil.setCurrentIndex(0)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    chebx_terminos.setChecked(False)
btn_limpiar.clicked.connect(limpiar)

formulario.addRow(QLabel("Nombre: "), txt_nombre)
formulario.addRow(QLabel("Apellido: "), txt_apellido)
formulario.addRow(QLabel("Cedula: "), txt_cedula)
formulario.addRow(QLabel("Celular: "), txt_celular)
formulario.addRow(QLabel("Dirección: "), txt_direccion)
formulario.addRow(QLabel("Estado civil: "), cbx_estado_civil)


columna.addLayout(formulario)
columna.addLayout(lgenero)
columna.addWidget(chebx_terminos)
fila.addWidget(btn_guardar)
fila.addWidget(btn_limpiar)
columna.addWidget(tabla)
columna.addLayout(fila)

# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
