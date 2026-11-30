import numpy as np
import matplotlib.pyplot as plt

lectura_num = np.loadtxt( #----LECTURA DE ARCHIVO
    "equiposChampions.csv",
    delimiter=",", 
    skiprows=1,
    usecols=(2, 3, 4, 5, 6),
    dtype=int,
)

lectura_char= np.loadtxt(
    "equiposChampions.csv",
    delimiter=",",
    skiprows=1,
    usecols=(0, 1),
    dtype=str,

)


#---CÁLCULO DE PUNTOS

ganados= lectura_num[:,0]
empatados= lectura_num[:,1]
perdidos= lectura_num[:,2]
goles_favor= lectura_num[:,3]
goles_contra= lectura_num[:,4]

puntos=(ganados*3) + (empatados)
dif_goles=goles_favor-goles_contra



#---ESCRITURA DE ARCHIVO
tabla_datos=np.column_stack((
    lectura_char[:,0],
    lectura_char[:,1],
    puntos,
    dif_goles
))
np.savetxt(
    "tabla_posiciones.csv",
    tabla_datos,    
    delimiter=",",
    fmt="%s",
    header="Equipo,país,puntos,diferencia de goles",
    comments=""
)


#---CREACIÓN Y EXPORTACIÓN DE GRÁFICA
rgb_255 = (146, 15, 229)
rgba_norm = (rgb_255[0]/255, rgb_255[1]/255, rgb_255[2]/255, 0.6)
nom_equipos=lectura_char[:,0]
plt.bar(nom_equipos,puntos, color=rgba_norm)

plt.title("Gráfica comparativa de equipos")
plt.xlabel("Equipos")
plt.ylabel("Puntos")
plt.xticks(rotation=45, ha="right")
plt.savefig("./grafica_comparativa.png",
    dpi=300, #Resolución del gráfico
    bbox_inches="tight")

plt.show()
