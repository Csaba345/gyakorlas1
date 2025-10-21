jegyek = [5,2,3,4,4,5,5,5,1,2,2,3,4,5,5,5,4,3,3,]

import feladatok

atlag=feladatok.jegyek_atlag(jegyek)
print(atlag)

print("Hány darab ötös van:",  feladatok.hany_db_ötös(jegyek))

print("Elégtelenek száma:", feladatok.hany_db_elégtelen(jegyek))
