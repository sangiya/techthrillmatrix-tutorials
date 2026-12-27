from opentelemetry import metrics, trace
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import InMemoryMetricReader
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import (
    ConsoleSpanExporter, SimpleSpanProcessor)


def show(span):
    ms = (span.end_time - span.start_time) / 1_000_000
    trace_id = f"{span.context.trace_id:032x}"[:6]
    return f"{trace_id}  {span.name:<12} {ms:4.0f} ms\n"


provider = TracerProvider()
provider.add_span_processor(
    SimpleSpanProcessor(ConsoleSpanExporter(formatter=show)))
trace.set_tracer_provider(provider)

reader = InMemoryMetricReader()
metrics.set_meter_provider(MeterProvider([reader]))
