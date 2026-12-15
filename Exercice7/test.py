from ressource import Ressource
import gc

r = Ressource("Fichier de données")
r.utiliser()

del r

gc.collect()