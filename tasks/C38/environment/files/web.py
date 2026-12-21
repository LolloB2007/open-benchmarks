from html import escape
def landing(config,words,lang,extra=''):
    event=config['event']; title=escape(event['name'])
    return f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title></head><body><main><h1>{title}</h1><p>{event["date"]} · {escape(event["venue"])}</p><a href="/register?lang={lang}">{words["register"]}</a>{extra}</main></body></html>'
