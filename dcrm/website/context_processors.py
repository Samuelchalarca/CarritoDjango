def base_template(request):
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return {'base_template': 'website/ajax_base.html'}
    return {'base_template': 'base.html'}
