from urllib.parse import quote_plus
from django.core.management.base import BaseCommand
from web.models import ContenidoApartado, LugarTuristico


def maps_link(nombre, extra=""):
    q = quote_plus(f"{nombre} {extra} Villa de Allende Estado de Mexico".strip())
    return f"https://www.google.com/maps/search/?api=1&query={q}"


class Command(BaseCommand):
    help = "Carga 8 fichas por apartado y 6 por cada subsección de artesanías sin imágenes"

    def handle(self, *args, **options):
        fichas_apartados = [
            # --- TRADICIONES (8) ---
            ("tradiciones", "San José Villa de Allende", "Bendición de Semillas",
             "Tradición agrícola del 2 de febrero donde las familias llevan maíz, frijol y haba al templo para pedir buenas cosechas."),
            ("tradiciones", "Cabecera Municipal", "Día de Muertos Mazahua",
             "Los días 1 y 2 de noviembre se colocan altares con flor de cempasúchil, pan tradicional, veladoras y ofrendas para los difuntos."),
            ("tradiciones", "Villa de Allende", "Feria de la Barbacoa",
             "Celebración gastronómica y cultural donde los productores locales comparten barbacoa de horno tradicional acompañada de danza y música."),
            ("tradiciones", "Comunidades Agrícolas", "Fiesta de San Isidro Labrador",
             "Cada 15 de mayo se realizan procesiones con yuntas adornadas, música de banda y oraciones por el buen temporal."),
            ("tradiciones", "San Felipe Santiago", "Danza de los Santiagueros",
             "Representación tradicional con vestimenta bordada, máscaras y música de violín y tambor durante las fiestas patronales."),
            ("tradiciones", "Bosencheve", "Peregrinación al Señor del Cerrito",
             "Caminata comunitaria con estandartes, flores y cantos tradicionales que reúne a familias de distintas localidades."),
            ("tradiciones", "San Jerónimo Totoltepec", "Enflorada y Ceremonia del Copal",
             "Ritual mazahua de agradecimiento en el que se sahúma con copal y se colocan collares de flores a autoridades y padrinos."),
            ("tradiciones", "San Cayetano", "Posadas y Pastorelas Comunitarias",
             "Recorridos decembrinos por los barrios con cánticos tradicionales, piñatas de barro y ponche caliente."),

            # --- TEXTILES (8) ---
            ("textiles", "San Felipe Santiago", "Quexquémitl Bordado en Punto de Cruz",
             "Prenda femenina tradicional tejida en lana o manta con motivos florales y geométricos de colores vivos."),
            ("textiles", "Villa de Allende", "Faja Mazahua Tejida en Telar de Cintura",
             "Cinturón artesanal elaborado hilo por hilo con figuras de aves, estrellas y grecas ancestrales."),
            ("textiles", "San Pablo Malacatepec", "Chincuete o Falda Plisada Tradicional",
             "Falda amplia de lana o tela plisada que forma parte esencial de la indumentaria de gala de la mujer mazahua."),
            ("textiles", "Sabana del Rosario", "Blusa de Manta con Bordado Floral",
             "Blusa confeccionada a mano con detalles geométricos y flores en mangas y cuello."),
            ("textiles", "Los Berros", "Rebozo de Lana Teñido Naturalmente",
             "Prenda versátil tejida en telar con flecos anudados a mano, ideal para el clima fresco de la montaña."),
            ("textiles", "San Jerónimo Totoltepec", "Servilletas y Manteles Ceremoniales",
             "Piezas textiles utilizadas en fiestas y ofrendas, bordadas con simetría y simbolismo comunitario."),
            ("textiles", "El Jacal", "Morral Mazahua de Lana Tejida",
             "Bolso resistente con asa larga y diseños tradicionales usado en el trabajo diario y festividades."),
            ("textiles", "Loma de Juárez", "Gabán y Jorongo de Lana Pura",
             "Prenda masculina abrigadora tejida en telar tradicional con franjas y figuras geométricas."),

            # --- GASTRONOMÍA (8) ---
            ("gastronomia", "Platillos", "Barbacoa de Borrego en Horno de Tierra",
             "Carne cocida lentamente con pencas de maguey y piedras volcánicas, servida con consomé y salsa borracha."),
            ("gastronomia", "Platillos", "Mole Rojo Tradicional Mazahua",
             "Preparado con mezcla de chiles secos, especias y chocolate de metate, acompañado de guajolote o pollo."),
            ("gastronomia", "Platillos", "Quelites y Hongos de Lluvia Guisados",
             "Platillo de temporada recolectado en los bosques de Villa de Allende, sazonado con epazote y chile verde."),
            ("gastronomia", "Antojitos", "Tamales de Ceniza y de Haba",
             "Tamales tradicionales envueltos en hoja de maíz, acompañados de salsa verde o mole de fiesta."),
            ("gastronomia", "Antojitos", "Gorditas de Maíz Azul con Requesón",
             "Elaboradas a mano en comal de barro con maíz criollo, rellenas de requesón, quelites o chicharrón."),
            ("gastronomia", "Bebidas", "Pulque Natural y Curados de Temporada",
             "Bebida ancestral extraída del aguamiel de maguey, servida natural o curada con frutas de la región."),
            ("gastronomia", "Bebidas", "Atole Agrio de Maíz Morado",
             "Bebida caliente fermentada suavemente y preparada con maíz morado, ideal para las mañanas frías."),
            ("gastronomia", "Postres", "Conservas de Tejocote y Durazno Criollo",
             "Frutas de huerto cocidas lentamente con piloncillo y canela según recetas familiares."),

            # --- ARTESANÍAS: CERÁMICA (6) ---
            ("artesanias", "ceramica", "Ollas de Barro Bruñido para Frijoles",
             "Piezas moldeadas a mano y cocidas en horno de leña que conservan el calor y sabor tradicional."),
            ("artesanias", "ceramica", "Cazuelas Moleras de Barro Rojo",
             "Recipientes amplios con asas reforzadas diseñados para cocinar mole y guisos festivos."),
            ("artesanias", "ceramica", "Jarros Chocolateros con Decorado Floral",
             "Jarros individuales esmaltados y pintados a mano para servir atole, café de olla o chocolate."),
            ("artesanias", "ceramica", "Comales de Barro Curado",
             "Discos delgados de barro preparados para cocer tortillas de maíz criollo de manera uniforme."),
            ("artesanias", "ceramica", "Sahumerios y Copaleros Ceremoniales",
             "Piezas utilizadas en celebraciones y altares para quemar copal e incienso."),
            ("artesanias", "ceramica", "Cántaros de Agua de Cuello Estrecho",
             "Vasijas tradicionales que mantienen el agua fresca gracias a la porosidad natural del barro."),

            # --- ARTESANÍAS: FIGURAS (6) ---
            ("artesanias", "figuras", "Muñeca Tradicional Mazahua de Trapo",
             "Muñeca elaborada artesanalmente con trenzas de estambre, listones de colores y vestimenta típica."),
            ("artesanias", "figuras", "Figuras de Danzantes en Miniatura",
             "Representaciones detalladas de los danzantes de las fiestas patronales con sus trajes y accesorios."),
            ("artesanias", "figuras", "Animales del Bosque Tallados en Madera",
             "Pequeñas esculturas de venados, aves y ardillas talladas en madera local."),
            ("artesanias", "figuras", "Nacimientos Artesanales de Barro Policromado",
             "Conjuntos de figuras moldeadas y pintadas a mano para los altares navideños."),
            ("artesanias", "figuras", "Miniaturas de Escenas Cotidianas Mazahuas",
             "Representaciones de mujeres tejiendo en telar o cocinando en fogón tradicional."),
            ("artesanias", "figuras", "Figuras Decorativas de Ocoxal y Fibra",
             "Adornos y pequeñas figuras tejidas con agujas de pino recolectadas en los bosques del municipio."),

            # --- ARTESANÍAS: ACCESORIOS (6) ---
            ("artesanias", "accesorios", "Aretes Bordados en Punto de Cruz",
             "Aretes ligeros con bastidor de madera o metal y microbordados florales mazahuas."),
            ("artesanias", "accesorios", "Collares y Gargantillas de Chaquiras",
             "Accesorios tejidos con cuentas de colores formando flores y patrones simétricos."),
            ("artesanias", "accesorios", "Listones y Trenzas Ceremoniales",
             "Cintas tejidas con estambres de colores vivos utilizadas para adornar el cabello en festividades."),
            ("artesanias", "accesorios", "Pulseras Tejidas en Telar de Cintura",
             "Brazaletes artesanales con grecas tradicionales y cierres trenzados a mano."),
            ("artesanias", "accesorios", "Monederos y Carteras con Bordado Típico",
             "Accesorios de uso diario confeccionados en manta y lana con motivos florales."),
            ("artesanias", "accesorios", "Prendedores y Broches de Estambre y Lana",
             "Detalles decorativos hechos a mano para complementar rebozos, sacos y blusas."),

            # --- ARTESANÍAS: CESTERÍA (6) ---
            ("artesanias", "cesteria", "Canastas Tejidas de Vara y Palma",
             "Recipientes resistentes con asa trenzada utilizados para compras y recolección."),
            ("artesanias", "cesteria", "Tortilleros de Ocoxal y Palma",
             "Cestas con tapa ajustada que conservan calientes las tortillas recién hechas."),
            ("artesanias", "cesteria", "Chiquihuites Tradicionales de Carrizo",
             "Canastos hondos de tejido firme empleados en labores agrícolas y almacenamiento."),
            ("artesanias", "cesteria", "Petates Tejidos de Tule Natural",
             "Tapetes artesanales elaborados mediante entrelazado manual transmitido por generaciones."),
            ("artesanias", "cesteria", "Fruteros y Paneras de Fibra Vegetal",
             "Piezas decorativas y funcionales tejidas con patrones en espiral."),
            ("artesanias", "cesteria", "Sopladores de Palma para Fogón",
             "Abanicos tejidos a mano indispensables para avivar las brasas en la cocina tradicional."),

            # --- ARTESANOS (8) ---
            ("artesanos", "San Felipe Santiago", "Taller Textil Familia Martínez",
             "Especialistas en quexquémitl, fajas y blusas bordadas en punto de cruz con técnicas heredadas."),
            ("artesanos", "San Pablo Malacatepec", "Alfarería Tradicional Don Gregorio",
             "Elaboración de ollas, cazuelas y comales de barro cocidos en horno tradicional de leña."),
            ("artesanos", "Sabana del Rosario", "Tejedoras de Lana Ñatho",
             "Colectivo de mujeres artesanas dedicadas al hilado, teñido natural y tejido en telar de cintura."),
            ("artesanos", "Bosencheve", "Artesanías de Ocoxal del Bosque",
             "Creación de tortilleros, canastas y figuras decorativas con agujas de pino recolectadas de forma sustentable."),
            ("artesanos", "Los Berros", "Taller de Rebozos y Gabanes El Telar",
             "Confección de rebozos de lana, gabanes y morrales con diseños geométricos mazahuas."),
            ("artesanos", "San Jerónimo Totoltepec", "Cestería de Carrizo y Palma La Esperanza",
             "Producción artesanal de chiquihuites, canastas y petates para el hogar y el campo."),
            ("artesanos", "Loma de Juárez", "Muñecas y Bordados Raíces Mazahuas",
             "Elaboración de muñecas tradicionales de trapo, aretes bordados y accesorios típicos."),
            ("artesanos", "Cabecera Municipal", "Cocina y Conservas Tradicionales Doña Elena",
             "Preparación artesanal de mole de metate, conservas de frutas criollas y pan de fiesta."),
        ]

        creados_ap = 0
        for apartado, subcat, titulo, desc in fichas_apartados:
            _, created = ContenidoApartado.objects.get_or_create(
                apartado=apartado,
                subcategoria=subcat,
                titulo=titulo,
                defaults={
                    "descripcion": desc,
                    "enlace_maps": maps_link(titulo, subcat),
                    "imagen_estatica": "",
                },
            )
            if created:
                creados_ap += 1

        # --- TURISMO (8 LugaresTuristicos) ---
        lugares_turismo = [
            ("Parque Nacional Bosencheve", "natural", "Bosencheve, Villa de Allende, Estado de México",
             "Área natural protegida con extensos bosques de pino y oyamel, lagunas y senderos ideales para caminata y ecoturismo."),
            ("Parroquia de San José Villa de Allende", "historico", "Centro, Villa de Allende, Estado de México",
             "Templo principal de la cabecera municipal y punto de reunión de las festividades patronales y ceremonias tradicionales."),
            ("Laguna de San Felipe Santiago", "natural", "San Felipe Santiago, Villa de Allende, Estado de México",
             "Cuerpo de agua rodeado de paisajes rurales donde se observan aves locales y se disfruta de la tranquilidad del entorno."),
            ("Mirador Cerro del Cacique", "natural", "Villa de Allende, Estado de México",
             "Punto panorámico desde donde se aprecian los valles, bosques y comunidades agrícolas del municipio."),
            ("Corredor Gastronómico de la Barbacoa", "gastronomico", "Carretera Toluca - Zitácuaro, Villa de Allende",
             "Zona reconocida por sus hornos tradicionales de barbacoa de borrego, consomé y tortillas hechas a mano."),
            ("Centro Cultural y Artesanal Mazahua", "cultural", "Cabecera Municipal, Villa de Allende, Estado de México",
             "Espacio dedicado a la difusión de la lengua, textiles, alfarería y expresiones artísticas del pueblo mazahua."),
            ("Hacienda y Ex-Casco de San Pablo Malacatepec", "historico", "San Pablo Malacatepec, Villa de Allende, Estado de México",
             "Vestigio arquitectónico histórico que relata el pasado agrícola y comunitario de la región."),
            ("Bosque y Manantiales de Sabana del Rosario", "natural", "Sabana del Rosario, Villa de Allende, Estado de México",
             "Paraje natural con manantiales de agua cristalina, senderos boscosos y convivencia comunitaria."),
        ]

        creados_tur = 0
        for nombre, cat, ubic, desc in lugares_turismo:
            _, created = LugarTuristico.objects.get_or_create(
                nombre=nombre,
                defaults={
                    "categoria": cat,
                    "ubicacion": ubic,
                    "enlace_maps": maps_link(nombre),
                    "descripcion": desc,
                    "imagen_estatica": "",
                    "destacado": True,
                },
            )
            if created:
                creados_tur += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Listo: {creados_ap} fichas de apartados y {creados_tur} lugares turísticos cargados."
            )
        )