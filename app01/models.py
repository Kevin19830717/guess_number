from django.db import models
from django.utils import timezone
import random
# Create your models here.


class guess_number(models.Model):
    user_number = models.CharField(max_length=8, blank=False)
    number_a = models.SmallIntegerField(default=0)
    number_b = models.SmallIntegerField(default=0)
    created_at = models.DateTimeField(default=timezone.now)
    session_key = models.CharField(default='default', max_length=40)

    def create(self):
        if self.generated_number is None:
            cnt = 0
            while True:
                num = random.randint(1000, 9999)
                num_str = str(num)
                if len(set(num_str)) == 4:
                    self.generated_number = set(num_str)
                    return self.generated_number
        else:
            return set(self.generated_number)

    def reset_game(self):
        self.generated_number = None
        #self.save()
        return self.create()


class SimpleGameRecord(models.Model):
    user_id = models.CharField(max_length=64, verbose_name='用户标识')
    user_number = models.CharField(max_length=4, verbose_name='猜测数字')
    number_a = models.SmallIntegerField(default=0, verbose_name='正确数字个数')
    number_b = models.SmallIntegerField(default=0, verbose_name='位置正确个数')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='猜测时间')

    class Meta:
        verbose_name = '游戏记录'
        verbose_name_plural = '游戏记录'
        ordering = ['created_at']
