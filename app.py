import streamlit as st

st.set_page_config(page_title="Quiz Master", page_icon="🎯", layout="centered")

st.title("🎯 Quiz Master")
st.markdown("---")

# Inicializar estado
if "puntos" not in st.session_state:
    st.session_state.puntos = 0
if "pregunta_actual" not in st.session_state:
    st.session_state.pregunta_actual = 0
if "categoria" not in st.session_state:
    st.session_state.categoria = None
if "preguntas" not in st.session_state:
    st.session_state.preguntas = []
if "quiz_activo" not in st.session_state:
    st.session_state.quiz_activo = False

# Datos de las categorías
CATEGORIAS = {
    "1": {
        "nombre": "Ciencias Naturales",
        "preguntas": [
            ["¿Qué necesitan las plantas para vivir?", ["Agua", "Plástico", "Metal", "Vidrio"], "1"],
            ["¿En qué estado está el hielo?", ["Líquido", "Sólido", "Gas", "Vapor"], "2"],
            ["¿Qué planeta habitamos?", ["Marte", "Venus", "Tierra", "Júpiter"], "3"],
            ["¿Cuántos sentidos tiene el ser humano?", ["3", "4", "5", "6"], "3"],
            ["¿Qué gas respiramos principalmente para vivir?", ["Oxígeno", "Helio", "Hidrógeno", "Nitrógeno"], "1"],
            ["¿Qué órgano bombea la sangre?", ["Pulmón", "Corazón", "Estómago", "Cerebro"], "2"],
            ["¿Cómo se llama el agua en estado gaseoso?", ["Hielo", "Lluvia", "Vapor", "Nieve"], "3"],
            ["¿Qué astro ilumina la Tierra durante el día?", ["Luna", "Sol", "Marte", "Venus"], "2"],
            ["¿Qué necesitan los seres humanos para respirar?", ["Oxígeno", "Arena", "Carbón", "Sal"], "1"],
            ["¿Qué parte de la planta absorbe agua?", ["Flor", "Tallo", "Raíz", "Fruto"], "3"],
            ["¿Cuántos días tiene un año normal?", ["300", "365", "400", "200"], "2"],
            ["¿Qué provoca la lluvia?", ["El ciclo del agua", "El viento solamente", "La Luna", "El fuego"], "1"],
            ["¿Qué animal es un mamífero?", ["Tiburón", "Delfín", "Tortuga", "Rana"], "2"],
            ["¿Qué material se obtiene de los árboles?", ["Papel", "Vidrio", "Hierro", "Plástico"], "1"],
            ["¿Qué recurso natural necesitamos para beber?", ["Petróleo", "Agua", "Gas", "Carbón"], "2"],
            ["¿Qué estrella está más cerca de la Tierra?", ["Sirio", "Sol", "Vega", "Polaris"], "2"],
            ["¿Qué tipo de energía produce el Sol?", ["Solar", "Nuclear artificial", "Sonora", "Mecánica"], "1"],
            ["¿Qué debemos hacer con la basura reciclable?", ["Quemarla", "Tirarla al río", "Separarla", "Enterrarla"], "3"],
            ["¿Qué capa de la Tierra pisamos?", ["Núcleo", "Corteza", "Manto", "Atmósfera"], "2"],
            ["¿Qué necesitan los animales para sobrevivir?", ["Agua y alimento", "Teléfonos", "Plástico", "Electricidad"], "1"]
        ]
    },
    "2": {
        "nombre": "Física",
        "preguntas": [
            ["¿Cuál es la unidad de fuerza?", ["Metro", "Newton", "Litro", "Segundo"], "2"],
            ["¿Qué mide un termómetro?", ["Masa", "Temperatura", "Distancia", "Velocidad"], "2"],
            ["¿Cuál es la velocidad aproximada de la luz?", ["300 km/s", "300000 km/s", "100 km/s", "500 km/s"], "2"],
            ["¿Qué fuerza nos mantiene en el suelo?", ["Fricción", "Gravedad", "Magnetismo", "Tensión"], "2"],
            ["¿En qué unidad se mide la masa?", ["Kilogramo", "Metro", "Segundo", "Newton"], "1"],
            ["¿Qué energía tiene un objeto en movimiento?", ["Térmica", "Cinética", "Química", "Solar"], "2"],
            ["¿Qué instrumento mide la corriente eléctrica?", ["Regla", "Amperímetro", "Balanza", "Termómetro"], "2"],
            ["¿Qué pasa con el sonido en el vacío?", ["Viaja rápido", "No se propaga", "Se duplica", "Se convierte en luz"], "2"],
            ["¿Cuál es la unidad de tiempo del Sistema Internacional?", ["Metro", "Segundo", "Litro", "Gramo"], "2"],
            ["¿Qué es la energía?", ["Capacidad de realizar trabajo", "Una distancia", "Un color", "Un material"], "1"],
            ["¿Qué ocurre cuando frotamos dos objetos?", ["Puede producirse electricidad estática", "Desaparecen", "Se vuelven agua", "Pierden masa"], "1"],
            ["¿Qué tipo de lente utiliza una lupa?", ["Cóncava", "Convexa", "Plana", "Opaca"], "2"],
            ["¿Qué mide un velocímetro?", ["Temperatura", "Velocidad", "Masa", "Fuerza"], "2"],
            ["¿Qué partícula tiene carga negativa?", ["Protón", "Neutrón", "Electrón", "Átomo"], "3"],
            ["¿Qué unidad mide la energía?", ["Joule", "Metro", "Litro", "Ampere"], "1"],
            ["¿Qué material conduce bien la electricidad?", ["Madera", "Plástico", "Cobre", "Goma"], "3"],
            ["¿Qué es la fricción?", ["Una fuerza que se opone al movimiento", "Una temperatura", "Una luz", "Una masa"], "1"],
            ["¿Cómo se transmite el calor en los metales?", ["Conducción", "Evaporación", "Reflexión", "Congelación"], "1"],
            ["¿Qué instrumento mide la presión atmosférica?", ["Barómetro", "Cronómetro", "Balanza", "Brújula"], "1"],
            ["¿Qué ley relaciona fuerza, masa y aceleración?", ["Ley de Ohm", "Segunda ley de Newton", "Ley de Hooke", "Ley de Boyle"], "2"]
        ]
    },
    "3": {
        "nombre": "Biología",
        "preguntas": [
            ["¿Cuál es la unidad básica de la vida?", ["Átomo", "Célula", "Tejido", "Órgano"], "2"],
            ["¿Qué organelo produce energía en la célula?", ["Núcleo", "Mitocondria", "Ribosoma", "Membrana"], "2"],
            ["¿Qué contiene la información genética?", ["ADN", "Agua", "Glucosa", "Oxígeno"], "1"],
            ["¿Qué órgano usamos para respirar?", ["Corazón", "Pulmones", "Estómago", "Riñones"], "2"],
            ["¿Cómo se llama el proceso por el que las plantas producen alimento?", ["Respiración", "Fotosíntesis", "Digestión", "Fermentación"], "2"],
            ["¿Qué sistema transporta la sangre?", ["Digestivo", "Circulatorio", "Nervioso", "Óseo"], "2"],
            ["¿Qué animal es vertebrado?", ["Lombriz", "Medusa", "Perro", "Pulpo"], "3"],
            ["¿Qué parte del cuerpo controla los pensamientos?", ["Corazón", "Cerebro", "Pulmón", "Hígado"], "2"],
            ["¿Cuántos cromosomas tiene normalmente una persona?", ["23", "46", "50", "12"], "2"],
            ["¿Qué células transportan oxígeno en la sangre?", ["Glóbulos rojos", "Neuronas", "Plaquetas", "Glóbulos blancos"], "1"],
            ["¿Qué estudia la botánica?", ["Animales", "Plantas", "Planetas", "Rocas"], "2"],
            ["¿Qué estudia la zoología?", ["Animales", "Estrellas", "Minerales", "Clima"], "1"],
            ["¿Qué organismo produce su propio alimento?", ["Productor", "Consumidor", "Depredador", "Parásito"], "1"],
            ["¿Qué parte de la célula controla sus actividades?", ["Núcleo", "Pared", "Citoplasma", "Vacuola"], "1"],
            ["¿Qué vitamina produce la piel con ayuda de la luz solar?", ["Vitamina A", "Vitamina C", "Vitamina D", "Vitamina B12"], "3"],
            ["¿Qué órgano ayuda a filtrar la sangre?", ["Riñón", "Pulmón", "Estómago", "Cerebro"], "1"],
            ["¿Cómo se llaman los animales que comen plantas?", ["Carnívoros", "Herbívoros", "Omnívoros", "Insectívoros"], "2"],
            ["¿Qué estructura protege el cerebro?", ["Costillas", "Cráneo", "Columna", "Pelvis"], "2"],
            ["¿Qué sistema coordina los movimientos del cuerpo?", ["Nervioso", "Digestivo", "Respiratorio", "Excretor"], "1"],
            ["¿Qué es un ecosistema?", ["Seres vivos y su ambiente", "Un solo animal", "Una roca", "Un órgano"], "1"]
        ]
    },
    "4": {
        "nombre": "Astronomía",
        "preguntas": [
            ["¿Cuál es el planeta más cercano al Sol?", ["Venus", "Mercurio", "Marte", "Tierra"], "2"],
            ["¿Cuál es el planeta más grande?", ["Saturno", "Neptuno", "Júpiter", "Marte"], "3"],
            ["¿Cómo se llama nuestra galaxia?", ["Andrómeda", "Vía Láctea", "Sombrero", "Triángulo"], "2"],
            ["¿Qué es la Luna?", ["Una estrella", "Un satélite natural", "Un planeta", "Un cometa"], "2"],
            ["¿Cuántos planetas hay en el sistema solar?", ["7", "8", "9", "10"], "2"],
            ["¿Qué estrella está en el centro del sistema solar?", ["Sirio", "Sol", "Vega", "Polaris"], "2"],
            ["¿Qué planeta es conocido como el planeta rojo?", ["Venus", "Marte", "Júpiter", "Mercurio"], "2"],
            ["¿Qué planeta tiene anillos muy visibles?", ["Saturno", "Tierra", "Marte", "Mercurio"], "1"],
            ["¿Qué es un agujero negro?", ["Una estrella común", "Una región con gravedad muy intensa", "Un planeta", "Una luna"], "2"],
            ["¿Cómo se llama el movimiento de la Tierra sobre sí misma?", ["Traslación", "Rotación", "Orbitación", "Inclinación"], "2"],
            ["¿Cuánto tarda la Tierra en dar una vuelta al Sol?", ["24 horas", "Un mes", "Un año", "Una semana"], "3"],
            ["¿Qué causa las fases de la Luna?", ["Su posición respecto a la Tierra y el Sol", "El clima", "Las nubes", "El viento"], "1"],
            ["¿Cuál es el planeta más alejado del Sol?", ["Urano", "Neptuno", "Saturno", "Júpiter"], "2"],
            ["¿Qué es una estrella?", ["Una bola de gas que produce luz", "Una roca", "Un satélite", "Un planeta"], "1"],
            ["¿Qué instrumento se usa para observar objetos lejanos del espacio?", ["Microscopio", "Telescopio", "Termómetro", "Barómetro"], "2"],
            ["¿Qué planeta es conocido por sus temperaturas muy altas?", ["Venus", "Marte", "Neptuno", "Urano"], "1"],
            ["¿Qué es un cometa?", ["Un cuerpo de hielo y polvo", "Una estrella", "Un planeta gigante", "Una galaxia"], "1"],
            ["¿Cómo se llama nuestra estrella más cercana?", ["La Luna", "El Sol", "Sirius", "Betelgeuse"], "2"],
            ["¿Qué planeta tiene una gran mancha roja?", ["Marte", "Júpiter", "Venus", "Mercurio"], "2"],
            ["¿Qué teoría explica el origen del universo?", ["Teoría atómica", "Big Bang", "Teoría celular", "Teoría de Newton"], "2"]
        ]
    }
}

# Menú principal
if not st.session_state.quiz_activo:
    st.subheader("Elige una categoría")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🌱 Ciencias Naturales", use_container_width=True):
            st.session_state.categoria = "1"
            st.session_state.preguntas = CATEGORIAS["1"]["preguntas"]
            st.session_state.puntos = 0
            st.session_state.pregunta_actual = 0
            st.session_state.quiz_activo = True
            st.rerun()
        if st.button("🧬 Biología", use_container_width=True):
            st.session_state.categoria = "3"
            st.session_state.preguntas = CATEGORIAS["3"]["preguntas"]
            st.session_state.puntos = 0
            st.session_state.pregunta_actual = 0
            st.session_state.quiz_activo = True
            st.rerun()
    
    with col2:
        if st.button("⚡ Física", use_container_width=True):
            st.session_state.categoria = "2"
            st.session_state.preguntas = CATEGORIAS["2"]["preguntas"]
            st.session_state.puntos = 0
            st.session_state.pregunta_actual = 0
            st.session_state.quiz_activo = True
            st.rerun()
        if st.button("🌌 Astronomía", use_container_width=True):
            st.session_state.categoria = "4"
            st.session_state.preguntas = CATEGORIAS["4"]["preguntas"]
            st.session_state.puntos = 0
            st.session_state.pregunta_actual = 0
            st.session_state.quiz_activo = True
            st.rerun()

# Quiz activo
else:
    preguntas = st.session_state.preguntas
    idx = st.session_state.pregunta_actual
    total = len(preguntas)
    
    if idx < total:
        pregunta = preguntas[idx]
        st.subheader(f"Pregunta {idx + 1} de {total}")
        st.write(f"*{pregunta[0]}*")
        
        opciones = pregunta[1]
        respuesta_usuario = st.radio(
            "Elige tu respuesta:",
            options=opciones,
            index=None,
            key=f"resp_{idx}"
        )
        
        if st.button("Responder", type="primary"):
            if respuesta_usuario is None:
                st.warning("Selecciona una opción")
            else:
                correcta_idx = int(pregunta[2]) - 1
                correcta = opciones[correcta_idx]
                
                if respuesta_usuario == correcta:
                    st.success("✅ Correcto! +10 puntos")
                    st.session_state.puntos += 10
                else:
                    st.error(f"❌ Incorrecto. La respuesta correcta era: *{correcta}*")
                
                st.session_state.pregunta_actual += 1
                st.rerun()
    
    else:
        # Resultados finales
        puntos = st.session_state.puntos
        st.balloons()
        st.subheader("🎉 ¡Terminaste la categoría!")
        st.metric("Puntuación", f"{puntos} / 200")
        
        if puntos >= 150:
            st.success("¡Muy buen trabajo! 🏆")
        elif puntos >= 100:
            st.info("Buen intento 👍")
        else:
            st.warning("Sigue practicando 💪")
        
        if st.button("Volver al menú"):
            st.session_state.quiz_activo = False
            st.session_state.pregunta_actual = 0
            st.session_state.puntos = 0
            st.rerun()