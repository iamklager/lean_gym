from kivy.lang.builder import Builder
from kivymd.uix.boxlayout import BoxLayout
from kivy_garden.graph import Graph, MeshLinePlot, LinePlot, ScatterPlot
from kivy.clock import Clock
from kivymd.uix.label import MDLabel
from datetime import datetime, timedelta

from ....settings.constants import N_LAST_DATES


class BodyWeightHistoryChart(BoxLayout):
    Builder.load_file("app/screens/body_weight/widgets/body_weight_history_chart.kv")

    def render_graph(self, app) -> None:
        history = app.data_handler.body_weight["history"]
        n = len(history)
        self.ids.box_layout.clear_widgets()
        # Break condition if no history is available
        if n == 0:
            self.ids.box_layout.add_widget(MDLabel(
                text="No history available.",
                halign="center"
            ))
            return
        graph_data = []
        for i in range(n):
            date_str = history[i]["Date"]
            time_str = history[i]["Time"] if history[i]["Time"] != '' else '00:00:00'
            date_time = f"{date_str} {time_str}"
            date_time = datetime.strptime(date_time, "%Y-%m-%d %H:%M:%S")
            if i == 0:
                base_time = date_time
            x = (date_time - base_time).total_seconds() / 60
            y = history[i]["BodyWeight"]
            graph_data.append((x, y))
        xmin = graph_data[0][0]
        xmax = graph_data[n-1][0]
        ymin = min([record['BodyWeight'] for record in history]) - 1
        ymax = max([record['BodyWeight'] for record in history]) + 1
        point_color = app.theme_cls.onSurfaceColor
        tick_color = app.theme_cls.outlineColor
        border_color = app.theme_cls.primaryColor
        border_color[3] = 0.5
        label_color = app.theme_cls.onSurfaceColor
        x_label_interval = int(xmax - xmin) / N_LAST_DATES
        graph = Graph(
            x_ticks_major=x_label_interval,
            y_ticks_major=1,
            y_grid_label=True,
            x_grid_label=True,
            padding=5,
            x_grid=False,
            y_grid=False,
            xmin=xmin,
            xmax=xmax,
            ymin=ymin,
            ymax=ymax,
            background_color = [1, 1, 1, 0],
            border_color = border_color,
            tick_color = tick_color
        )
        # Add a plot (non-interactive)
        line_plot = LinePlot(color=point_color, line_width=2)
        line_plot.points = graph_data
        scatter_plot = ScatterPlot(color=point_color, point_size=10)
        scatter_plot.points = graph_data
        graph.add_plot(line_plot)
        graph.add_plot(scatter_plot)
        # This is very dumb
        def change_tick_label_colors(dt):
            for i in range(len(graph._x_grid_label)):
                label_text = base_time + timedelta(seconds=i * x_label_interval * 60)
                label_text = label_text.strftime("%Y-%m-%d %H:%M:%S")
                graph._x_grid_label[i].text = label_text
                graph._x_grid_label[i].color = label_color
            for label in graph._y_grid_label:
                label.color = label_color
        Clock.schedule_once(change_tick_label_colors, 0)
        self.ids.box_layout.add_widget(graph)
