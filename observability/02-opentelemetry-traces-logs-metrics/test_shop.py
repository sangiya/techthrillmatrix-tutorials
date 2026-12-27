from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import (
    InMemorySpanExporter)

import shop
import telemetry

spans = InMemorySpanExporter()
telemetry.provider.add_span_processor(SimpleSpanProcessor(spans))


def test_one_order_is_one_trace():
    spans.clear()
    shop.order(10)
    found = spans.get_finished_spans()
    names = [s.name for s in found]
    assert names == ["check_stock", "pay", "order"]
    assert len({s.context.trace_id for s in found}) == 1


def test_log_has_the_trace_number(capsys):
    spans.clear()
    shop.order(2)
    number = spans.get_finished_spans()[0].context.trace_id
    assert f"{number:032x}"[:6] in capsys.readouterr().out


def test_orders_are_counted():
    data = telemetry.reader.get_metrics_data()
    metric = data.resource_metrics[0].scope_metrics[0].metrics[0]
    assert sum(p.value for p in metric.data.data_points) == 2
