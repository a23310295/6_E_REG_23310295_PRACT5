#¿Qué es?

#Es un algoritmo de la teoría de grafos que encuentra un Árbol de Expansión Mínimo (o Máximo). Funciona de manera "codiciosa" (greedy) ordenando todas las aristas por su peso y añadiéndolas una a una al árbol, siempre y cuando la arista no forme un ciclo con las que ya fueron seleccionadas.

#¿Para qué sirve?

#Sirve para conectar un conjunto de puntos distribuidos de la manera más económica posible (Kruskal Mínimo) o para encontrar la estructura de conexiones con mayor resistencia, capacidad o prioridad (Kruskal Máximo), evitando redundancias o bucles infinitos en la red.

#¿Cómo se implementa en el mundo?
#Diseño de redes de fibra óptica: Conectar servidores de distintas ciudades minimizando los kilómetros totales de cable de alta velocidad.

#Tendido de tuberías de gas o petróleo: Para conectar múltiples estaciones de distribución reduciendo el impacto ambiental y el costo de excavación.

#Análisis de clusters en Machine Learning: Se usa en algoritmos de agrupamiento (Clustering) para identificar cómo se relacionan grupos de datos basados en sus distancias máximas o mínimas.

#¿Cómo lo implementarías en tu vida?

#Organización de cables en tu habitación: Si tienes una computadora, dos monitores, bocinas y una consola, puedes usar la lógica de Kruskal para unirlos a la corriente usando la menor cantidad de barras multicontacto y extensiones.

#Planificación de un viaje multidestino: Si vas a visitar a varios familiares que viven en colonias distintas, ordenas las distancias de menor a mayor para conectarlos en un itinerario que te haga gastar el mínimo de gasolina.

#Kruskal Mínimo: Lo usaría para enlazar la comunicación de telemetría de todos los drones en el aire usando la potencia mínima de transmisión necesaria entre ellos. Al ordenar las conexiones por menor distancia, se ahorra drásticamente la batería de radio de cada unidad.

#Kruskal Máximo: Lo implementaría para situaciones de emergencia por interferencias. Si el entorno tiene ruido electromagnético, la aplicación ordenaría los enlaces de mayor a menor según la calidad o potencia de la señal. Al aplicar Kruskal Máximo, el software diseña instantáneamente el árbol de comunicación más fuerte y resistente a interferencias para que ningún dron pierda el control, garantizando la máxima seguridad de la misión."*
