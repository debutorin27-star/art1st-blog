from django import forms
from .models import Post, Tag


class PostForm(forms.ModelForm):
    tags_text = forms.CharField(
        label="Теги",
        required=False,
        help_text="Перечислите через запятую (например: python, django)",
    )

    class Meta:
        model = Post
        fields = ["title", "content", "status"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Pre-fill tags_text on edit
        if self.instance and self.instance.pk:
            current = list(self.instance.tags.values_list("name", flat=True))
            if current:
                self.fields["tags_text"].initial = ", ".join(current)

    @staticmethod
    def parse_tags(raw: str):
        if not raw:
            return []
        names = [t.strip() for t in raw.split(",")]
        # deduplicate while preserving order
        seen = set()
        result = []
        for name in names:
            if not name:
                continue
            if name.lower() in seen:
                continue
            seen.add(name.lower())
            result.append(name)
        return result

    def save_tags(self, post: Post):
        raw = self.cleaned_data.get("tags_text", "")
        names = self.parse_tags(raw)
        tags = []
        for name in names:
            tag, _ = Tag.objects.get_or_create(name=name)
            tags.append(tag)
        post.tags.set(tags)
