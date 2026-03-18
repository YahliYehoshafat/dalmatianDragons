from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.jaeger.thrift import JaegerExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace.export import (
    BatchSpanProcessor,
    ConsoleSpanExporter,
)


resource = Resource.create({
    "service.name": "pet-tracing"
})


provider = TracerProvider(resource=resource)
processor = BatchSpanProcessor(ConsoleSpanExporter())
provider.add_span_processor(processor)
# Sets the global default tracer provider
trace.set_tracer_provider(provider)


jaeger_exporter = JaegerExporter(
    agent_host_name="jaeger",
    agent_port=6831,
)
jaeger_processor = BatchSpanProcessor(jaeger_exporter)
provider.add_span_processor(jaeger_processor)


eat_tracer = trace.get_tracer("pet.eat")
sleep_tracer = trace.get_tracer("pet.sleep")
play_tracer = trace.get_tracer("pet.play")


def update_traits(traits, name: str, pet_type: str, 
                  action_name: str, hunger: int, energy: int, happiness: int, stage: str) -> None:
    traits.set_attribute("pet_name", name)
    traits.set_attribute("pet_type", pet_type)
    traits.set_attribute("action_name", action_name)
    traits.set_attribute(f"hunger_{stage}", hunger)
    traits.set_attribute(f"energy_{stage}", energy)
    traits.set_attribute(f"happiness_{stage}", happiness)
