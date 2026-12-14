
import logging
import os

from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import (
    OTLPSpanExporter,
)
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

logger = logging.getLogger("fs10")

def configure_tracing():
    resource = Resource.create(
        {
            "service.name": "fs10-backend",
            "service.version": "1.0.0",
        }
    )

    provider = TracerProvider(resource=resource)

    otlp_endpoint = os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT")

    if otlp_endpoint:
        exporter = OTLPSpanExporter(
            endpoint=f"{otlp_endpoint.rstrip('/')}/v1/traces"
        )
        provider.add_span_processor(BatchSpanProcessor(exporter))
    else:
        logger.info(
            "OTLP endpoint not configured; traces will not be exported."
        )

    trace.set_tracer_provider(provider)


def get_tracer():
    return trace.get_tracer("fs10-backend")
