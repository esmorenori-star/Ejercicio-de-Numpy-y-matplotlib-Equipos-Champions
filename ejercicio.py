import numpy as np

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
print(dif_goles)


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
    fmt=["%s","%s","%d","%d"],
    header="Equipo, país, puntos, diferencia de goles",
    comments=""
)