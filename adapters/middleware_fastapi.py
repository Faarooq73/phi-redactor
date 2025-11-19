from starlette.middleware.base import BaseHTTPMiddleware
from phi_core.detector import detect_phi
from phi_core.audit import audit_event

class PHIMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        body = await request.body()
        text = body.decode(errors="ignore")

        detections = detect_phi(text)

        if detections:
            audit_event("api_request_phi", request.url.path, len(detections))

        response = await call_next(request)
        return response
