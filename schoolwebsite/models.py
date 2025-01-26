from django.db import models

# Create your models here.
class ErpLogin(models.Model):
    userid = models.CharField(max_length=122,  null=True, blank=True)
    password = models.CharField(max_length=122,  null=True, blank=True)
    image = models.ImageField(upload_to='uploads/', default='uploads/default.jpg')

    def __str__(self):
        return 'userid: '+self.userid + ' ' +' Password: ' + self.password