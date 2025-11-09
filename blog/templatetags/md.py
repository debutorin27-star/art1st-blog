from django import template
import markdown as md

register = template.Library()

@register.filter(name="markdown")
def markdown(value):
    return md.markdown(value or "", extensions=["extra"])

