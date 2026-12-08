"""Payload do create_product dos separadores. Uso: python3 -I cad.py <sku>"""
import sys, json, glob, os
s=sys.argv[1]; prata=(s=='221301389')
POL='<p><a href="https://www.joiaspetmom.com.br/garantia-e-cuidados/">Garantia e cuidados</a> · <a href="https://www.joiaspetmom.com.br/trocas-e-devolucoes/">Trocas e devoluções</a> · <a href="https://www.joiaspetmom.com.br/politica-de-envio/">Envio</a> 🐾</p>'
if prata:
    nome='Berloque separador tubo liso 4 mm em prata 925'; mat='prata 925'; brilho='prata espelhada'
    cor='Corrente veneziana Prata 925'; url='https://www.joiaspetmom.com.br/produtos/corrente-veneziana-prata925-venm/'
    lig=''; dica='Guarde sequinho, num saquinho só dele e longe de perfume e umidade, para a prata manter o brilho.'
    tmat=['prata 925','joia de prata']; seo_t='Berloque Separador Tubo Liso 4 mm Prata 925 | PetMom'
else:
    nome='Berloque separador tubo liso 4 mm banhado a ouro 18k'; mat='semijoia banhada a ouro 18k'; brilho='ouro espelhado'
    cor='Corrente veneziana banhada a ouro 18k'; url='https://www.joiaspetmom.com.br/produtos/corrente-veneziana-folheado-em-ouro18k-ttl9/'
    lig='<br>Liga que restringe cádmio e chumbo, conforme a portaria 43 do INMETRO'; dica='Coloque o colar depois do perfume e do creme e guarde sequinho, num saquinho só dele, para o brilho durar mais.'
    tmat=['banhado a ouro 18k']; seo_t='Berloque Separador Tubo Liso 4 mm Banhado a Ouro 18k'
desc=(f"<p>Um detalhe pequenino que deixa a sua veneziana com cara de joia montada.</p>\n"
 f"<p>Um tubinho liso de {brilho}, com 4 mm, que passa pela corrente veneziana. Use sozinho no centro do colo, um de cada lado do pingente ou entre os pets da coleção Mini Raças.</p>\n"
 "<p><strong>Importante:</strong> o preço é de <strong>1 separador</strong> (unidade). A corrente e os pingentes das fotos são ilustrativos e vendidos separadamente.</p>\n"
 f"<p><strong>Por que você vai amar</strong><br>• Minimalista: tubo liso de 4 mm, sem pedras nem gravação.<br>• Segura o pingente no centro: um separador de cada lado.<br>• Você muda a montagem quando quiser.</p>\n"
 f"<p><strong>Detalhes e medidas</strong><br>Material: {mat}<br>Comprimento: 4 mm<br>Diâmetro (aro): 4 mm<br>Uso: somente em corrente veneziana<br>Vendido por unidade<br>Corrente: não acompanha<br>Embalagem: caixinha e cartão PetMom{lig}</p>\n"
 f"<p><strong>Combine com:</strong> <a href=\"{url}\">{cor}</a></p>\n"
 f"<p><strong>Dica de amiga:</strong> para o pingente ficar centralizado, use dois separadores, um de cada lado. {dica} Veja <a href=\"https://www.joiaspetmom.com.br/garantia-e-cuidados/\">Garantia e cuidados</a>.</p>\n"+POL)
seo_d=f"Separador tubo liso de 4 mm em {'prata 925' if prata else 'banhado a ouro 18k'} para corrente veneziana. Centraliza o pingente ou separa os pets da coleção Mini Raças. Vendido por unidade."
tags=['berloque separador','separador','separador de corrente','separador tubo','corrente veneziana','mini racas',*tmat,'joia pet','monte seu colar']
cats=[39812387,39819756,41384974,42494247,39819726]
R='/home/user/petmom-fotos/produtos'
alts=['capa: separador tubo liso de 4 mm','usando: separador na corrente veneziana no colo','detalhe: separador passando pela corrente veneziana','medidas: 4 mm de comprimento e 4 mm de aro']
imgs=[{"src":f"https://raw.githubusercontent.com/diegoluisbedin-max/petmom-fotos/main/produtos/{s}/galeria/{os.path.basename(f)}","position":i+1,"alt":{"pt_BR":f"{nome} - {alts[i]}"}} for i,f in enumerate(sorted(glob.glob(f'{R}/{s}/galeria/*.jpg')))]
p=dict(name={"pt":nome},description={"pt":desc},published=False,requires_shipping=True,seo_title={"pt":seo_t},seo_description={"pt":seo_d},tags=tags,categories=cats,images=imgs,
  variants=[dict(sku=s,mpn=s,price=15.00,weight=0.01,depth=13,width=17,height=5)])
assert len(seo_t.encode())<=70 and len(seo_d)<=320, (len(seo_t.encode()),len(seo_d))
import re; w=len(re.sub('<[^>]+>',' ',desc.split('<p><strong>Detalhes')[0]).split()); print('palavras 1-3:',w,file=sys.stderr)
print(json.dumps(p,ensure_ascii=False))
