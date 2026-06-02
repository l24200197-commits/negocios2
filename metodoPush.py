# Método Push

inventario = 10
pronostico = [25, 30, 20, 35, 25]      # Lo que se planea producir
demanda_real = [30, 25, 40, 30, 20]    # Lo que realmente se produce
produccion = pronostico.copy()          # Produce según pronóstico


print("Día | Pronóstico | Producción | Demanda | Inventario final")
print("--------------------------------------------------------")
for dia in range(5):
    # Se produce antes de que llegue la demanda (Push)
    inventario += produccion[dia]
    
    # Demanda real del día (la misma que el pronóstico en este ejemplo)
    demanda_real = pronostico[dia]
    
    # Se atiende la demanda
    if inventario >= demanda_real:
        inventario -= demanda_real
        demanda_atendida = demanda_real
    else:
        # si no alcanza, se atiende lo que hay
        demanda_atendida = inventario
        inventario = 0
    
    # Resultados del día
    print(dia+1, "  |", pronostico[dia], "       |", produccion[dia], 
          "        |", demanda_atendida, "       |", inventario)