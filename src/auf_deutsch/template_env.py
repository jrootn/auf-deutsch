from __future__ import annotations

from fastapi.templating import Jinja2Templates

from auf_deutsch.paths import package_path


class CompatibleJinja2Templates(Jinja2Templates):
    """Support both old and current TemplateResponse calling styles."""

    def TemplateResponse(self, *args, **kwargs):  # noqa: N802 - upstream API uses PascalCase
        if args and isinstance(args[0], str):
            name = args[0]
            context = args[1] if len(args) > 1 else kwargs.pop("context")
            request = context.get("request")
            if request is None:
                raise KeyError("TemplateResponse context must include 'request'.")
            return super().TemplateResponse(request, name, context, **kwargs)
        return super().TemplateResponse(*args, **kwargs)


templates = CompatibleJinja2Templates(directory=str(package_path("templates")))
templates.env.filters["enumerate"] = enumerate
