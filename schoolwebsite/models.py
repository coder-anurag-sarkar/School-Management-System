from django.db import models

# Create your models here.
class ErpLogin(models.Model):
    userid = models.CharField(max_length=122, null=True, blank=True, unique=True) 
    password = models.CharField(max_length=122, null=True, blank=True)
    name = models.CharField(max_length=122, null=True, blank=True)
    
    post = models.CharField(max_length=50, choices=[('student', 'Student'), ('teacher', 'Teacher')], null=True, blank=True)
    designation = models.CharField(
        max_length=50,
        choices=[('class teacher', 'Class teacher'), ('subject teacher', 'Subject teacher')],
        null=True,
        blank=True
    )
    class_Name = models.CharField(
        max_length=10,
        choices=[(str(j), str(j)) for j in range(6, 13)],
        null=True,
        blank=True
    )
    
    image = models.ImageField(upload_to='uploads/', default='uploads/default.jpg')

    def __str__(self):
        return f"userid: {self.userid} | name: {self.name} | post: {self.post}"
    


class Attendance(models.Model):
    student = models.ForeignKey(ErpLogin, on_delete=models.CASCADE)
    date = models.DateField()
    is_present = models.BooleanField(default=False)

    class Meta:
        unique_together = ('student', 'date')  # No duplicate attendance for same day

    def __str__(self):
        return f"{self.student.name} - {self.date} - {'Present' if self.is_present else 'Absent'}"    
