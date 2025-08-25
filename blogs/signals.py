
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.models import User
from .models import Comment, Post

@receiver(post_save, sender=Comment)
def send_comment_notification(sender, instance, created, **kwargs):
    if created:
        subject = f'New comment on your post: {instance.post.title}'
        message = f'''
        Hi {instance.post.author.first_name},
        
        {instance.user.username} commented on your post "{instance.post.title}":
        
        "{instance.text}"
        
        View the post: http://127.0.0.1:8000{instance.post.get_absolute_url()}
        
        Best regards,
        Blog Team
        '''
        
        try:
            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER or 'noreply@blog.com',
                [instance.post.author.email],
                fail_silently=False,
            )
        except Exception as e:
            print(f"Email sending failed: {e}")

@receiver(post_save, sender=Post)
def send_new_post_notification(sender, instance, created, **kwargs):
    if created and instance.is_published:
        # Get all users except the author
        subscribers = User.objects.exclude(id=instance.author.id)
        
        subject = f'New Blog Post: {instance.title}'
        message = f'''
        Hello,
        
        A new blog post has been published by {instance.author.username}:
        
        Title: {instance.title}
        
        Read the full post: http://127.0.0.1:8000{instance.get_absolute_url()}
        
        Best regards,
        Blog Team
        '''
        
        recipient_emails = [user.email for user in subscribers if user.email]
        
        if recipient_emails:
            try:
                send_mail(
                    subject,
                    message,
                    settings.EMAIL_HOST_USER or 'noreply@blog.com',
                    recipient_emails,
                    fail_silently=False,
                )
            except Exception as e:
                print(f"Email sending failed: {e}")