from django.db import models

# Create your models here.
class BlogPost(models.Model):
    blog_img = models.ImageField(upload_to='static/assets/images/blogs/')
    blog_title = models.CharField(max_length=100)
    blog_short = models.CharField(max_length=100)
    blog_info1 = models.CharField(max_length=1000)
    blog_info_title2 = models.CharField(max_length=100)
    blog_info2 = models.CharField(max_length=1000)
    blog_info_title3 = models.CharField(max_length=100)
    blog_info3 = models.CharField(max_length=1000)

    def __str__(self):
        return self.blog_title


class GamePost(models.Model):
    game_name = models.CharField(max_length=50)
    game_img = models.CharField(max_length=1000) 
    game_code = models.CharField(max_length=1000)

    def __str__(self):
        return self.game_name

class YogaType(models.Model):
    yoga_type = models.CharField(max_length=100)

    def __str__(self):
        return self.yoga_type

class YogaVideos(models.Model):
    yoga_type = models.ForeignKey(YogaType, on_delete=models.CASCADE)
    yoga_vid = models.CharField(max_length=500)
    yoga_title = models.CharField(max_length=500)
    yoga_banner = models.CharField(max_length=500)

    def __str__(self):
        return self.yoga_title


class DoctorPost(models.Model):
    doctor_name = models.CharField(max_length=100)
    doctor_type = models.CharField(max_length=50)
    doctor_spec = models.CharField(max_length=100)
    doctor_img = models.CharField(max_length=500)
    doctor_wp_no = models.CharField(max_length=50)
    doctor_desc = models.CharField(max_length=1000)
    doctor_loc = models.CharField(max_length=5000)

    def __str__(self):
        return self.doctor_name
    