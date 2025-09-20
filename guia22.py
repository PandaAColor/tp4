from lista_jedis import Lista_jedis
from Jedis import jedis
from lista import List

jedis_lista = List()

for jedi in jedis:
    jedi = Lista_jedis(
        nombre= jedi["nombre"],
        maestros= jedi["maestros"],
        colores= jedi["colores_sable"],
        especie= jedi["especie"]
    )
    jedis_lista.append(jedi)

#A
def order_by_name(item):
    return item.nombre
jedis_lista.add_criterion("name", order_by_name)

def order_by_species(item):
    return item.especie

jedis_lista.add_criterion("especie", order_by_species)

jedis_lista.sort_by_criterion('name')

print("orden por nombre")
jedis_lista.show()
print()
print("orden por especie")
jedis_lista.sort_by_criterion('especie')
jedis_lista.show()

#B
def buscar_informacion (lista = List(), valor = str):
    busqueda= lista.search(valor, 'name')
    elemento = lista[busqueda]
    if elemento == None:
        return "personaje no disponible en lista"
    else:
        return f"{elemento.nombre} - {elemento.especie} - maestros: {elemento.maestros} - sables de luz: {elemento.colores}"

print()
print(buscar_informacion(jedis_lista, "Ahsoka Tano"))
print(buscar_informacion(jedis_lista, "Kit Fisto"))

#C

def buscar_segun_maestro(lista = List(), maestro = str):
    lista_padawan = []
    for jedi in lista:
        maestros = jedi.maestros
        if maestros is not None:
            for persona in maestros:
                if persona == maestro:
                    lista_padawan.append(jedi)
    return lista_padawan

padawan = buscar_segun_maestro(jedis_lista, 'Yoda')
print()
print("aprendices de Yoda:")
for jedi in padawan:
    print(jedi)

padawan = buscar_segun_maestro(jedis_lista, 'Luke Skywalker')
print()
print('aprendices de Luke Skywalker:')
for jedi in padawan:
    print(jedi)

#D

def filtrar_especie(lista = List(), especie = str):
    lista_especie = []
    for jedi in lista:
        if jedi.especie == especie:
            lista_especie.append(jedi)
    return lista_especie

print()
especie_buscada = 'Humano'
busqueda_especie = filtrar_especie(jedis_lista, especie_buscada)
print(f'{especie_buscada}s: ')
for elemento in busqueda_especie:
    print(elemento)

especie_buscada = "Twi'lek"
busqueda_especie = filtrar_especie(jedis_lista, especie_buscada)
print(f'{especie_buscada}s: ')
for elemento in busqueda_especie:
    print(elemento)

#E
def primera_letra(lista = List(), valor = str):
    lista_personajes = []
    for jedi in lista:
        if jedi.nombre.startswith((valor)):
            lista_personajes.append(jedi)
    return lista_personajes

letra = "A"
busqueda =primera_letra(jedis_lista, letra)
print()
print(f'Jedis que empiezan con {letra}: ')
for jedi in busqueda:
    print(jedi)

#F

def colores(lista = List()):
    lista_jedis = []
    for jedi in lista:
        if len(jedi.colores)>1:
            lista_jedis.append(jedi)
    return lista_jedis

print()
print('jedis con que han usado más de un color de sable de luz:')
busqueda = colores(jedis_lista)
for jedi in busqueda:
    print(f'{jedi} - sables de luz: {jedi.colores}')

#G
def buscar_por_color(lista= List(), color = str):
    lista_jedis = []
    for jedi in lista:
        if color in jedi.colores:
            lista_jedis.append(jedi)
    return lista_jedis

print()
color = "Amarillo"
busqueda = buscar_por_color(jedis_lista, color)
print(f'Jedis que han usado {color} en su sable de luz:')
for jedi in busqueda:
    print(f"{jedi} - colores: {jedi.colores}")

print()
color = "Violeta"
busqueda = buscar_por_color(jedis_lista, color)
print(f'Jedis que han usado {color} en su sable de luz:')
for jedi in busqueda:
    print(f"{jedi} - colores: {jedi.colores}")

#H
maestro = 'Qui-Gon Jin'
busqueda =buscar_segun_maestro(jedis_lista, maestro)
print()
if len(busqueda)>0:
    print(f'aprendices de {maestro}:')
    for jedi in padawan:
        print(jedi)
else: 
    print(f'{maestro} no tiene aprendices')

maestro = 'Mace Windu'
busqueda =buscar_segun_maestro(jedis_lista, maestro)
print()
if len(busqueda)>0:
    print(f'aprendices de {maestro}:')
    for jedi in padawan:
        print(jedi)
else: 
    print(f'{maestro} no tiene aprendices')