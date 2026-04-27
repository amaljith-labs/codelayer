def seo_settings(request):
    from django.conf import settings
    return {
        'global_noindex': getattr(settings, 'SEO_NOINDEX_ALL', False)
    }