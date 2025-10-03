import qrcode
img = qrcode.make('https://www.youtube.com/watch?v=OAR8Rxn4F4A&list=RDOAR8Rxn4F4A&start_radio=1')
type(img)  # qrcode.image.pil.PilImage
img.save("mafu_file.png")