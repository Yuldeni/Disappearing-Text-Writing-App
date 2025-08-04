from tkinter import *
import threading
import time
from tkinter import messagebox

root = Tk()
root.title("yuldeni - Disappearing Writing")
root.attributes('-fullscreen', True) #Permite que empieza app en pantalla completa
root.config(padx=50, pady=20, bg="gray88")

#Atributos esenciales para contador
contador = 5
timeout_id = None #Temporizador
escribiendo = False #¿Jugador está escribiendo?

def iniciar_contador():
    '''Inicia el contador. Evita que se congele la pantalla al iniciar un ciclo (en este caso la función 'cuenta_regresiva').'''
    threading.Thread(target=cuenta_regresiva, daemon=True).start()

def key_release(event):
    '''Detecta si se acaba de presionar una tecla, reinicia contador y vuelve a iniciarlo. '''
    global contador, timeout_id, escribiendo
    
    # Reinicia colores iniciales y contador
    contador = 5
    change_background(contador) 
    contador_tiempo.config(text=f"{contador}")

    escribiendo = True # Jugador está escribiendo

    # Manda llamar función para iniciar contador si el jugador dejó de escribir.
    if timeout_id is not None: # Si ya hay temporizador
        root.after_cancel(timeout_id) # Lo cancela
    timeout_id = root.after(500, iniciar_contador) # Reprograma temportizador pero espera 500ms para ejecutar la función

def cuenta_regresiva():
    '''Función que hace cuenta regresiva de contador, actualiza colores de ventana y contador. Detecta fin del tiempo. 
    La función se cancelará si el jugador vuelve a empezar a escribir.'''
    global contador, escribiendo

    escribiendo = False #Función se ejecuta si jugador deja de escribir

    while contador > 0:
        # print(contador)
        # Si el jugador empieza a escribir de nuevo, se cancela función
        if escribiendo:
            return
        
        #Actualiza colores de ventana y contador conforme disminuyen segundos
        contador -= 1
        change_background(contador)
        contador_tiempo.config(text=f"{contador}")
        time.sleep(1)
    
    # Si el tiempo llega a 0, se borra texto y emerge ventana.
    if contador <= 0:
        input.delete("1.0", "end")
        print("Acabó el tiempo")

        messagebox.showinfo(title="", message=f"Ni modo")

def change_background(time_left):
    '''Cambia color de fondo de ventana conforme disminuye el tiempo restante.'''
    colors = ["salmon4", "OrangeRed2", "DarkOrange1", "tan1", "navajo white", "gray88"]

    root.config(bg=colors[time_left])
    title.config(bg=colors[time_left])
    contador_tiempo.config(bg=colors[time_left])

# Creación de widgets
# Título en ventana
title = Label(text="The Most Dangerous Writing App", font=("Chiller", 40, "bold"), fg="maroon", bg="gray88")
title.pack(pady=20)

# Zona de escritura
input = Text(width=500, height=20, font=("Arial", 15), wrap="word")
input.pack()
input.focus() #Al iniciar app, cursor está en input
input.bind("<KeyRelease>", key_release) #Detecta cuando se suelta una tecla

# Botón de salida de la ventana (por pantalla completa)
boton_salir = Button(root, text="Exit", command=root.destroy, font=("Arial", 10))
boton_salir.pack(pady=20)

# Contador de tiempo restante
contador_tiempo = Label(text=f"{contador}", font=("Chiller", 35, "bold"), fg="maroon", bg="gray88")
contador_tiempo.pack()

root.mainloop()