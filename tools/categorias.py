# Categorías del directorio (las usan directorio.py y empresas.py).
# Para cambiar una foto, cambia la URL de la categoría aquí y ejecuta ambos generadores.
def W(i, w=600, h=450, al='al_c'):
    return f"https://static.wixstatic.com/media/{i}/v1/fill/w_{w},h_{h},{al},q_80,enc_auto/f.jpg"
def U(i, w=600):
    return f"https://images.unsplash.com/photo-{i}?w={w}&h=450&q=75&auto=format&fit=crop"
img = {
 'bride':'c27dd5_20012f2ec35f4d6ebaa9aca0aac0def8~mv2.jpg','bouquet':'c27dd5_7d8bb918c6e44fc0a9342774b46e130c~mv2.jpg',
 'bride2':'c27dd5_1e149a934946411fa7aafe89821bd1f8~mv2.png','candles':'c27dd5_ed82606c0e5e4f848a3ba458a0580430~mv2.png',
 'invite':'c27dd5_22dc5387ee8b441b8e9ffda7ba80a723~mv2.png','reception':'c27dd5_ea963ff5b18a45069006cc7590409f55~mv2.png',
 'cake':'nsplsh_66584175434d4559475934~mv2.jpg','aisle':'14032b9f91d34a688e3f6e12f5feeb57.jpg',
 'makeup':'c27dd5_91c6ed7fa4eb4a0d81f92a8209489408~mv2.jpg','chandelier':'nsplsh_b7e1518fa7af43c78e9589fb9c512d19~mv2.jpg',
 'bouquet2':'c27dd5_9339802e9f0442dbad43e4c9ad591cba~mv2.png','favors':'nsplsh_08488aa831924a7ca0d60eb37cc0364f~mv2.jpg',
 'brideStand':'c27dd5_747c2b30850c45fc8952a4f86298d3d6~mv2.png','cakes':'c27dd5_a9cd6a7672ac410b80c276320cafb908~mv2.png',
 'beachBride':'c27dd5_ccfe4d32c0d842d0a32bf9e0eef44ac9~mv2.jpg','rings':'c27dd5_4fda063cae1a4315815bd9af4793473c~mv2.jpg',
 'girl':'c27dd5_f56ac0ae5d4e4214acf2379e3c951c5d~mv2.jpg','couple':'c27dd5_6ccda6bcd3384f0a95f72b10beda3f04~mv2.jpg',
 'glasses':'c27dd5_1517617e6a9a47d697eec98c5ff77b67~mv2.jpg','shellBouquet':'c27dd5_510a702447764178bf51fe6c73f30567~mv2.png',
}
G = [
 ('celebracion','La celebración',[
  ('recepcion','Salones de recepción','Salones elegantes para tu fiesta',W(img['reception']),'/lugares'),
  ('fincas','Fincas y haciendas','Bodas al aire libre en el Oriente y el Valle de Aburrá',U('1522673607200-164d1b6ce486'),'/lugares'),
  ('banquetes','Banquetes y catering','Menús, meseros y servicio a la mesa',U('1519225421980-715cb0215aed')),
  ('bar','Licores y bar','Barra libre, coctelería y brindis',W(img['glasses'])),
  ('mobiliario','Mobiliario y carpas','Sillas, mesas, carpas y lounge',U('1464366400600-7168b8af9bc3')),
 ]),
 ('decoracion','Decoración',[
  ('decoracion-bodas','Decoración de bodas','Ambientación completa de tu evento',U('1529636798458-92182e662485')),
  ('centros-de-mesa','Centros de mesa','Flores, velas y montajes que enamoran',W(img['candles'])),
  ('flores','Flores y ramos','Ramo de novia, boutonnieres y arreglos',W(img['bouquet2'])),
  ('iluminacion','Iluminación','Luces cálidas, escenografía y efectos',W(img['chandelier'])),
  ('mesa-dulce','Mesa dulce','Postres, estaciones y candy bar',W(img['cakes'])),
 ]),
 ('ceremonia','La ceremonia',[
  ('cursillo','Cursillo prematrimonial','Inscripción y fechas en Medellín',W(img['bride']),'/cursillo-prematrimonial-medellin'),
  ('iglesias','Iglesias y parroquias','Para casarte por la Iglesia en Medellín',U('1511285560929-80b456fea0bc')),
  ('decoracion-ceremonia','Decoración de ceremonia','Pasillo, altar y arcos florales',W(img['aisle'])),
  ('musica-ceremonia','Música para la ceremonia','Coros, violín, piano y cuartetos',U('1465495976277-4387d4b0b4c6')),
  ('mariposas','Mariposas y salida de iglesia','El momento más mágico al salir',U('1520854221256-17451cc331bf')),
 ]),
 ('novios','Novia y novio',[
  ('vestido-novia','Vestido de novia','Diseñadores, tiendas y alquiler',W(img['brideStand'],al='al_t')),
  ('traje-novio','Traje de novio','Trajes, smoking y accesorios',U('1550005809-91ad75fb315f')),
  ('pajes','Pajes y damas de honor','Vestidos y trajes para el cortejo',W(img['girl'],al='al_t')),
  ('belleza','Maquillaje y peinado','Maquilladoras y estilistas para novias',W(img['makeup'])),
  ('joyeria','Anillos y joyería','Argollas de matrimonio y compromiso',U('1606800052052-a08af7148866')),
  ('tiaras','Tiaras y accesorios','Tocados, velos y detalles para la novia',W(img['bride2'],al='al_t')),
 ]),
 ('fiesta','Música y fiesta',[
  ('dj','DJ y sonido','Música, sonido e iluminación para la fiesta',U('1505236858219-8359eb29e329')),
  ('orquestas','Orquestas y grupos en vivo','Salsa, tropical, vallenato y más',U('1583939003579-730e3918a45a')),
  ('hora-loca','Hora loca y animación','Personajes, show y mucha alegría',U('1507608616759-54f48f0af0ee')),
 ]),
 ('foto','Foto y video',[
  ('fotografia','Fotografía de bodas','Fotógrafos para cada momento',U('1591604466107-ec97de577aff'),'/fotografos'),
  ('video','Video y dron','Película de tu boda y tomas aéreas',U('1532712938310-34cb3982ef74')),
  ('cabina-fotos','Cabina de fotos','Fotos divertidas para tus invitados',U('1515934751635-c81c6bc9a2d8')),
 ]),
 ('detalles','Los detalles',[
  ('invitaciones','Invitaciones y papelería','Tarjetas, sobres y señalética',W(img['invite'])),
  ('recordatorios','Recordatorios','Detalles para tus invitados',W(img['favors'])),
  ('bizcocho','Bizcocho de bodas','Ponqués de exhibición y repostería fina',W(img['cake']),'/bizcochos'),
  ('transporte','Transporte y carros','Carros clásicos y transporte de invitados',U('1537633552985-df8429e8048b'),'/carros-antiguos'),
 ]),
 ('planeacion','Planeación y viaje',[
  ('wedding-planner','Wedding planner','Organización de principio a fin',W(img['couple'])),
  ('luna-de-miel','Luna de miel y viajes','Destinos, planes y agencias',W(img['beachBride'])),
  ('hoteles','Hoteles para invitados','Alojamiento cerca de tu boda',U('1537633552985-df8429e8048b')),
  ('coveñas','Bodas en la playa · Coveñas','Noviademar: tu boda frente al mar',W(img['shellBouquet']),'/#covenas'),
 ]),
]
