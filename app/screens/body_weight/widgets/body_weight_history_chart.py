from kivy.lang.builder import Builder
from kivymd.uix.boxlayout import MDBoxLayout
from kivy_garden.graph import Graph, LinePlot, ScatterPlot
from kivy.clock import Clock
from kivymd.uix.label import MDLabel
from datetime import datetime, timedelta
from math import floor, ceil

from ....settings.constants import (
    N_X_AXIS_LABELS, N_Y_AXIS_LABELS, X_AXIS_DATE_FORMAT, X_AXIS_SPACING, Y_AXIS_SPACING
)


class BodyWeightHistoryChart(MDBoxLayout):
    Builder.load_file("app/screens/body_weight/widgets/body_weight_history_chart.kv")

    def render_graph(self, app) -> None:
        history = app.data_handler.body_weight["history"]
        current = app.data_handler.body_weight["current_body_weight"]
        if current is not None:
            history.append(current)
        n = len(history)
        self.clear_widgets()
        # Breakout condition if no history is available
        if n == 0:
            self.add_widget(MDLabel(
                text="No history available.",
                halign="center"
            ))
            return
        # Graph data prep
        graph_data = []
        current_date, current_time = app.data_handler.get_date_time()
        curent_datetime = f"{current_date} {current_time}"
        curent_datetime = datetime.strptime(curent_datetime, "%Y-%m-%d %H:%M:%S")
        end_time = curent_datetime + timedelta(days=X_AXIS_SPACING)
        for i in range(n):
            date_str = history[i]["Date"]
            time_str = history[i]["Time"]
            if time_str in ['', None]:
                time_str = "00:00:00"
            date_time = f"{date_str} {time_str}"
            date_time = datetime.strptime(date_time, "%Y-%m-%d %H:%M:%S")
            if i == 0:
                base_time = date_time - timedelta(days=X_AXIS_SPACING)
            x = (date_time - base_time).total_seconds() / 60
            y = history[i]["BodyWeight"]
            graph_data.append((x, y))
        xmin = 0
        xmax = (end_time - base_time).total_seconds() / 60
        ymin = floor(min([h["BodyWeight"] for h in history])) - Y_AXIS_SPACING
        ymax = ceil(max([h["BodyWeight"] for h in history])) + Y_AXIS_SPACING
        # The graph
        point_color = app.theme_cls.onSurfaceColor
        tick_color = app.theme_cls.outlineColor
        border_color = app.theme_cls.primaryColor
        border_color[3] = 0.5
        label_color = app.theme_cls.onSurfaceColor
        x_label_interval = ceil((xmax - xmin) / N_X_AXIS_LABELS)
        y_label_interval = ceil((ymax - ymin) / N_Y_AXIS_LABELS)
        graph = Graph(
            x_ticks_major=x_label_interval,
            y_ticks_major=y_label_interval,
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
        line_plot = LinePlot(color=point_color, line_width=2)
        line_plot.points = graph_data
        scatter_plot = ScatterPlot(color=point_color, point_size=10)
        scatter_plot.points = graph_data
        graph.add_plot(line_plot)
        graph.add_plot(scatter_plot)
        # This is very dumb
        def change_tick_label_colors(dt):
            for i in range(len(graph._x_grid_label)):
                graph._x_grid_label[i].color = label_color
                label_text = base_time + timedelta(seconds=i * x_label_interval * 60)
                label_text = label_text.strftime(X_AXIS_DATE_FORMAT)
                graph._x_grid_label[i].text = label_text
            for label in graph._y_grid_label:
                label.color = label_color
        Clock.schedule_once(change_tick_label_colors, 0)
        # Adding the widget
        self.add_widget(graph)
