"""Galeria do separador tubo 4 mm (uso só na corrente veneziana, Diego 08/12). Uso: python3 -I galeria.py <sku>"""
import sys, os
sys.path.insert(0,'/mnt/project-files/produtos/lote-07-12-bases'); sys.path.insert(0,'/mnt/project-files/produtos/lote-07-12-mini-racas')
import compor as C
R='/home/user/petmom-fotos/produtos'
s=sys.argv[1]
sl={'221301388':'berloque-separador-tubo-liso-4-mm-banhado-a-ouro-18k','221301389':'berloque-separador-tubo-liso-4-mm-em-prata-925'}[s]
out=f'{R}/{s}/galeria'; os.makedirs(out,exist_ok=True); g=lambda i:f'{out}/{sl}-{i:02d}.jpg'
f=lambda n:f'{R}/{s}/{s}_{n}.png'
C.save(C.sq(f('1_capa')),g(1))
C.faixa(f('2_usando'),g(2),'Imagem ilustrativa: corrente e pingente vendidos separadamente')
C.faixa(f('3_corrente'),g(3),'Para usar na corrente veneziana · corrente vendida separadamente')
C.medidas(f('1_capa'),g(4),'Medidas do separador','Comprimento: 4 mm|Diâmetro (aro): 4 mm|Para corrente veneziana|Vendido por unidade')
print('\n'.join(g(i) for i in range(1,5)))
