from django.db import models

# Create your models here.
# bissmilah , first nbdaw b enum (kima f tp gl , enum = type fih des valeurs limité , par exemple (admis , ajournnee , rattrapage))

#3ndna 4 : 
class ExpeditionStatut(models.TextChoices):
    PENDING = 'pending', 'Pending'
    TRANSIT = 'transit', 'In Transit'
    DELIVERED = 'delivered', 'Delivered'
    INCIDENT = 'incident', 'Incident'

class PaiementStatut(models.TextChoices):
    PENDING = 'pending', 'Pending'
    PAID = 'paid', 'Paid'
    RETARD = 'retard', 'Retard'

class VehiculeStatut(models.TextChoices):
    AVAILABLE = 'available', 'Available'
    IN_USE = 'in_use', 'In Use'
    EN_PANNE = 'en_panne', 'En Panne'
    INCIDENT = 'incident', 'Incident'

class IncidentType(models.TextChoices):
    RETARD = 'retard', 'Retard'
    PERTE = 'perte', 'Perte'
    ENDOMMAGEMENT = 'endommagement', 'Endommagement'
    PROBLEME_TECHNIQUE = 'probleme_technique', 'Problème Technique'

class ReclamationEtat(models.TextChoices):
    EN_COURS = 'en_cours', 'En Cours'
    RESOLUE = 'resolue', 'Résolue'
    ANNULEE = 'annulee', 'Annulée'
    #-----------------------------------------------------------
#ndefiniw acteurs 

class Client(models.Model):
  cl_nom = models.CharField(max_length=100)  
  cl_prenom = models.CharField(max_length=100) 
  cl_mail = models.EmailField(unique=True)  
  cl_address = models.CharField(max_length=200)  
  cl_solde = models.DecimalField(max_digits=10 , decimal_places=2 ,default=0.00) 
   #had la fonction n7tajoha f ga3 les classes bch f admin dash ma tjinach les noms d'attributs chiffré :
  def __str__(self):
    return f"{self.cl_nom} {self.cl_prenom}"
 
    

class chauffeur(models.Model):
  ch_nom = models.CharField(max_length=100) 
  ch_prenom = models.CharField(max_length=100 ) 
  permis_num = models.CharField(  max_length=100 , unique=True)  
  disponibilité = models.BooleanField(default=True) 
  def __str__(self):
    return f"{self.ch_nom} {self.ch_prenom}"
  

class Vehicule (models.Model):
  matricule = models.CharField(max_length=20 , unique=True)  
  status = models.CharField(max_length=100 , choices=VehiculeStatut.choices , default=VehiculeStatut.AVAILABLE )
  def __str__(self):
    return f"{self.matricule}"



class Destination(models.Model):
  ville = models.CharField(max_length=50)  
  pays =models.CharField(max_length=50)  
  zone_geo = models.CharField(max_length=100)  
  tarif = models.DecimalField(max_digits=10 ,  decimal_places=2) 

  def __str__(self):
    return f"{self.ville} {self.pays}"
  

class Type_service(models.Model):
  serice_nom= models.CharField(max_length=100)  
  parametre= models.CharField(max_length=500 , blank=True , null=True )

  def __str__(self):
    return f"{self.serice_nom}"

class Tarification(models.Model) :
  Type_service = models.ForeignKey(Type_service,on_delete = models.CASCADE , related_name="tarifications")
  tarif_poids =models.DecimalField(max_digits=10, decimal_places=2)  
  tarif_volume= models.DecimalField(max_digits=10, decimal_places=2) 

  def __str__(self):
    return f"{self.tarif_poids} {self.tarif_volume}"
  


  #les classes verts maintenant =>
class tournee (models.Model):
  date_tournee =models.DateTimeField(auto_now=True) 
  kiometrage = models.DecimalField(default=0 ,max_digits=10 , decimal_places=2) 
  consommation = models.DecimalField(max_digits=10, decimal_places=2 , null=True , blank= True) 

  vehicule = models.ForeignKey(Vehicule ,on_delete=models.SET_NULL , null=True , related_name='tournees') 
  chauffeur = models.ForeignKey(chauffeur , on_delete=models.SET_NULL , null=True) 
  def __str__(self):
            return f"Tournee {self.id} - {self.date_tournee}"


class Expedition(models.Model): 
    client = models.ForeignKey(Client , on_delete=models.CASCADE , related_name='expeditions') #demande

    destination = models.ForeignKey(Destination , on_delete=models.CASCADE , related_name="expeditions")#se deroule

    type_service = models.ForeignKey(Type_service , on_delete=models.SET_NULL , null=True)  #corrspond

    tournee = models.ForeignKey(tournee ,on_delete=models.SET_NULL ,null=True , related_name='expeditons' ) #transporter

    
    exp_poids =models.FloatField()  
    exp_volume = models.FloatField()  
    description=models.TextField(blank=True)  
    montant_total= models.FloatField(max_length =100)  
    statut =models.CharField(max_length=100 , choices=ExpeditionStatut.choices , default =ExpeditionStatut.PENDING )  

    def __str__(self):
        return f"Exp {self.id} - {self.statut}"
     

class Facture(models.Model):

  expedition = models.ForeignKey(Expedition , on_delete=models.CASCADE , related_name="facture") #couvre

  date_facture = models.DateField(auto_now=True)  
  montant_ht = models.FloatField(max_length=10)  
  montant_tva = models.FloatField(max_length=10)  
  montant_ttc= models.FloatField(max_length=10)  
  statut_paiment = models.CharField(max_length=20 , choices=PaiementStatut.choices , default=PaiementStatut.PENDING)

  def __str__(self):
        return f"Facture {self.id} for Exp {self.expedition.id}"


class Tracking (models.Model):
  expedition = models.ForeignKey(Expedition, on_delete=models.CASCADE, related_name='tracking_points')
  date_tracking = models.DateTimeField(auto_now=True)  
  statut_tracking = models.CharField(max_length=100)  
  lieu_tracking = models.CharField(max_length=200)  
  commentaire=models.TextField(blank=True , null=True)
 
  def __str__(self):
        return f"Track {self.id} - {self.lieu_tracking}" 


class incident (models.Model):
 expedition = models.ForeignKey(Expedition, on_delete=models.CASCADE, null=True, blank=True, related_name='incidents')
 tournee = models.ForeignKey(tournee, on_delete=models.CASCADE, null=True, blank=True, related_name='incidents')

 type_inc = models.CharField(  max_length=200 ,choices=IncidentType.choices)
 description_inc= models.TextField()  
 date_inc = models.DateTimeField(auto_now_add=True)

 def __str__(self):
        return f"Incident {self.type_inc} - {self.date_inc}"

class Reclamation (models.Model): 

  expedition = models.ForeignKey(Expedition, on_delete=models.CASCADE, related_name='reclamations')


  nature_reclamation = models.CharField(max_length=200)  
  date_reclamation = models.DateField(auto_now_add=True)  
  etat_traiatement= models.CharField(max_length=20 , choices=ReclamationEtat.choices , default=ReclamationEtat.EN_COURS)

  def __str__(self):
        return f"Recl {self.id} - {self.nature_reclamation}"




  
