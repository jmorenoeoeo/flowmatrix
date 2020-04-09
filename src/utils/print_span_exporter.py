import time

from opencensus.trace.base_exporter import Exporter
from opencensus.trace.samplers import AlwaysOnSampler
from opencensus.trace.tracer import Tracer


class PrintSpanExporter(Exporter):
    def export(self, span_datas):
        for span in span_datas:
            try:
                span_name = getattr(span, "name", "unknown")
                start_time = getattr(span, "start_time", None)
                end_time = getattr(span, "end_time", None)

                if start_time and end_time:
                    duration = (end_time - start_time).total_seconds()
                    print(f"[SPAN] duration={duration:.4f}s", flush=True)
                else:
                    print(f"[SPAN] name={span_name}, info timing unavailable", flush=True)
            except Exception as e:
                print(f"[SPAN] Error processing span: {e}", flush=True)


def simulated_work():
    print("Running simulated work...", flush=True)
    time.sleep(0.1)


def main():
    tracer = Tracer(exporter=PrintSpanExporter(), sampler=AlwaysOnSampler())

    with tracer.span(name="root-span"):
        print("Started root span", flush=True)
        simulated_work()

        with tracer.span(name="child-span"):
            print("Started span", flush=True)
            simulated_work()
            print("Finished span", flush=True)

        print("Finished span", flush=True)

    print("OpenCensus tracing test completed successfully!", flush=True)


if __name__ != "__main__":
    main()
