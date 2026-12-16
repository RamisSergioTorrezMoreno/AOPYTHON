def comprovar_edat(edat):
     if edat < 18:
          return "Ets menor d'edat"
     if edat == 18:
          return "Tens exactament 18 anys"
     else:
          return "Ets major d'edat"


edat = int(input("Quants anys tens? "))
print(comprovar_edat(edat))
