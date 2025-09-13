#conjuntos AuB
conjunto_a={1,3,5,7,9,11,13,15}
conjunto_b={2,4,6,8,10,12,14,16}

union=conjunto_a|conjunto_b
print(f"Esto es union: {union}")

#interseccion
conjunto_x={-2,-1,0,1,2,3,4,5,6,7,8,9,10}
conjunto_y={3,6,9,12,15,18,21}

conjunto_inter=conjunto_x.intersection(conjunto_y)
print(f"Esto es interseccion: {conjunto_inter}")

conjunto_e={3,4,5,6,}
conjunto_f={5,6,7,8}
conjunto_g={7,8,9,10}

interseccion=conjunto_e.intersection(conjunto_f)
print(f"La interseccion entre e y f es: {interseccion}")

#interseccion2=conjunto_g.intersection({interseccion}) 
#print(f"La interseccion entre g y {interseccion} es: {interseccion2}")

