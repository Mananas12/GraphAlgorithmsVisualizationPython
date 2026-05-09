import networkx as nx
import matplotlib.pyplot as plt
from translations import LANGUAGES
from matplotlib.widgets import Button, TextBox, RadioButtons
from matplotlib.patches import FancyBboxPatch
import copy

from algorithms import (
    dijkstra,
    bellman_ford,
    kahn_algorithm,
    tarjan_algorithm,
    kosaraju_algorithm,
    prim_algorithm
)


class GraphVisualizer:
    def __init__(self, graph):
        self.graph = graph
        self.directed_graph_backup = self.graph.copy()
        self.selected_algorithm = "Dijkstra"
        self.selected_language = "English"
        self.is_directed = True

        self.fig, (self.ax_graph, self.ax_table) = plt.subplots(1, 2, figsize=(19, 9))
        plt.subplots_adjust(left=0.25, right=0.75, bottom=0.08)
        
                
        mng = plt.get_current_fig_manager()
        mng.window.state('zoomed')

        self.pos = nx.spring_layout(self.graph, seed=42)

        self.steps = []
        self.current_step = 0
        self.last_run_algorithm = None
        self.compare_target_algorithm = None

        self.drag_mode = False
        self.dragged_node = None
        self.drag_threshold = 0.08

        self._is_rebuilding = False
        self.add_panel(0.03, 0.10, 0.18, 0.78)   # left controls
        self.add_panel(0.26, 0.10, 0.2, 0.76)   # graph area
        self.add_panel(0.52, 0.66, 0.47, 0.25)   # top right controls
        self.add_panel(0.52, 0.37, 0.47, 0.23)   # table area
        self.add_panel(0.52, 0.09, 0.47, 0.23)   # text / comparison area
        
        self.create_controls()

        self.fig.canvas.mpl_connect("button_press_event", self.on_press)
        self.fig.canvas.mpl_connect("motion_notify_event", self.on_motion)
        self.fig.canvas.mpl_connect("button_release_event", self.on_release)

        self.draw_graph(
            title=f"{self.tr('editable_graph')} | {self.tr('algorithm')}: {self.selected_algorithm}"
        )

    def add_panel(self, x, y, width, height):
        panel = FancyBboxPatch(
            (x, y),
            width,
            height,
            boxstyle="round,pad=0.018,rounding_size=0.03",
            transform=self.fig.transFigure,
            facecolor="#f8fafc",
            edgecolor="#bfbfbf",
            linewidth=1.2,
            zorder=-10
        )

        self.fig.patches.append(panel)

    def style_widgets(self):
        buttons = [
            self.btn_add_vertex,
            self.btn_delete_vertex,
            self.btn_add_edge,
            self.btn_delete_edge,
            self.btn_run,
            self.btn_compare,
            self.btn_prev,
            self.btn_next,
            self.btn_clear,
            self.btn_move
        ]

        for btn in buttons:
            btn.color = "#5e78a0ff"
            btn.hovercolor = "#313664FF"
            btn.ax.set_facecolor("#5e78a0ff")
            btn.label.set_fontweight("bold")
            btn.label.set_color("#F7F8F3")

        textboxes = [
            self.tb_vertex,
            self.tb_start,
            self.tb_end,
            self.tb_weight,
            self.tb_run_start
        ]

        for tb in textboxes:
            tb.color = "#ffffff"
            tb.hovercolor = "#f1f5f9"
            tb.ax.set_facecolor("#ffffff")

            tb.label.set_color("#111827")
            tb.label.set_fontweight("bold")

            tb.text_disp.set_color("#111827")
            tb.text_disp.set_fontweight("bold")

        radio_groups = [
            self.radio_algorithms,
            self.radio_language,
            self.radio_graph_type
        ]

        for radio in radio_groups:

            radio.ax.set_facecolor("#f8fafc")

            for label in radio.labels:
                label.set_fontsize(11)
                label.set_fontweight("bold")
                label.set_color("#1e293b")
    
    def tr(self, key, **kwargs):
        text = LANGUAGES[self.selected_language][key]

        if kwargs:
            text = text.format(**kwargs)

        return text.replace("\\n", "\n")

    def create_controls(self):
        x = 0.05
        y = 0.90
        step = 0.055

        y -= step
        ax_vertex = self.fig.add_axes([x, y, 0.14, 0.045])
        self.tb_vertex = TextBox(ax_vertex, self.tr("vertex"))

        y -= step
        ax_add_vertex = self.fig.add_axes([x, y, 0.14, 0.045])
        self.btn_add_vertex = Button(ax_add_vertex, self.tr("add_vertex"))

        y -= step
        ax_delete_vertex = self.fig.add_axes([x, y, 0.14, 0.045])
        self.btn_delete_vertex = Button(ax_delete_vertex, self.tr("delete_vertex"))

        y -= step
        ax_start = self.fig.add_axes([x, y, 0.14, 0.045])
        self.tb_start = TextBox(ax_start, self.tr("start"))

        y -= step
        ax_end = self.fig.add_axes([x, y, 0.14, 0.045])
        self.tb_end = TextBox(ax_end, self.tr("end"))

        y -= step
        ax_weight = self.fig.add_axes([x, y, 0.14, 0.045])
        self.tb_weight = TextBox(ax_weight, self.tr("weight"))

        y -= step
        ax_add_edge = self.fig.add_axes([x, y, 0.14, 0.045])
        self.btn_add_edge = Button(ax_add_edge, self.tr("add_edge"))

        y -= step
        ax_delete_edge = self.fig.add_axes([x, y, 0.14, 0.045])
        self.btn_delete_edge = Button(ax_delete_edge, self.tr("delete_edge"))

        y -= step
        ax_run_start = self.fig.add_axes([x, y, 0.14, 0.045])
        self.tb_run_start = TextBox(ax_run_start, self.tr("run_from"))

        y -= step
        ax_run = self.fig.add_axes([x, y, 0.14, 0.045])
        self.btn_run = Button(ax_run, self.tr("run"))

        y -= step
        ax_compare = self.fig.add_axes([x, y, 0.14, 0.045])
        self.btn_compare = Button(ax_compare, self.tr("compare"))
        self.btn_compare.on_clicked(self.compare_algorithms)

        y -= step
        ax_prev = self.fig.add_axes([x, y, 0.065, 0.045])
        ax_next = self.fig.add_axes([x + 0.075, y, 0.065, 0.045])

        self.btn_prev = Button(ax_prev, self.tr("prev"))
        self.btn_next = Button(ax_next, self.tr("next"))

        y -= step
        ax_clear = self.fig.add_axes([x, y, 0.14, 0.045])
        self.btn_clear = Button(ax_clear, self.tr("clear"))

        y -= step
        ax_move = self.fig.add_axes([x, y, 0.14, 0.045])
        self.btn_move = Button(ax_move, self.tr("move_vertex"))

        ax_radio = self.fig.add_axes([0.78, 0.68, 0.18, 0.22])
        self.radio_algorithms = RadioButtons(
            ax_radio,
            ("Dijkstra", "Bellman-Ford", "Kahn", "Tarjan", "Kosaraju", "Prim")
        )

        ax_lang = self.fig.add_axes([0.5748, 0.68, 0.14, 0.09])
        self.radio_language = RadioButtons(
            ax_lang,
            ("English", "Armenian")
        )

        ax_graph_type = self.fig.add_axes([0.5748, 0.81, 0.14, 0.09])
        self.radio_graph_type = RadioButtons(
            ax_graph_type,
            ("Directed", "Undirected")
        )

        self.radio_graph_type.on_clicked(self.select_graph_type)

        self.btn_add_vertex.on_clicked(self.add_vertex_from_input)
        self.btn_delete_vertex.on_clicked(self.delete_vertex_from_input)
        self.btn_add_edge.on_clicked(self.add_edge_from_input)
        self.btn_delete_edge.on_clicked(self.delete_edge_from_input)
        self.btn_run.on_clicked(self.run_selected_algorithm)
        self.btn_clear.on_clicked(self.clear_graph)
        self.btn_prev.on_clicked(self.prev_step)
        self.btn_next.on_clicked(self.next_step)
        self.btn_move.on_clicked(self.toggle_drag_mode)

        self.radio_algorithms.on_clicked(self.select_algorithm)
        self.radio_language.on_clicked(self.select_language)
        self.style_widgets()

    def select_language(self, label):
        if self.selected_language == label:
            return

        self.selected_language = label
        self.update_language_texts()

        self.draw_graph(
            title=f"{self.tr('editable_graph')} | {self.tr('algorithm')}: {self.selected_algorithm}"
        )

        self.fig.canvas.draw_idle()
    
    def update_language_texts(self):
        self.tb_vertex.label.set_text(self.tr("vertex"))
        self.btn_add_vertex.label.set_text(self.tr("add_vertex"))
        self.btn_delete_vertex.label.set_text(self.tr("delete_vertex"))

        self.tb_start.label.set_text(self.tr("start"))
        self.tb_end.label.set_text(self.tr("end"))
        self.tb_weight.label.set_text(self.tr("weight"))

        self.btn_add_edge.label.set_text(self.tr("add_edge"))
        self.btn_delete_edge.label.set_text(self.tr("delete_edge"))

        self.tb_run_start.label.set_text(self.tr("run_from"))
        self.btn_compare.label.set_text(self.tr("compare"))
        self.btn_run.label.set_text(self.tr("run"))

        self.btn_prev.label.set_text(self.tr("prev"))
        self.btn_next.label.set_text(self.tr("next"))

        self.btn_clear.label.set_text(self.tr("clear"))
        self.btn_move.label.set_text(self.tr("move_vertex"))
        self.fig.canvas.draw()

    def select_algorithm(self, label):
        if self._is_rebuilding:
            return

        self.selected_algorithm = label

        if label == "Prim":
            if self.is_directed:
                self.directed_graph_backup = self.graph.copy()
                self.graph = nx.Graph(self.graph)
                self.is_directed = False

        elif label in ("Kahn", "Tarjan", "Kosaraju"):
            if not self.is_directed:
                self.graph = self.directed_graph_backup.copy()
                self.is_directed = True

        self.update_layout()
        self.reset_steps()

        self.draw_graph(
            title=f"{self.tr('editable_graph')} | {self.tr('algorithm')}: {self.selected_algorithm}",
            calculation_text=self.tr("graph_type_auto", algorithm=self.selected_algorithm)
        )

    def select_graph_type(self, label):
        new_directed = label == "Directed"

        if self.is_directed == new_directed:
            return

        if new_directed:
            self.graph = self.directed_graph_backup.copy()
            self.is_directed = True
        else:
            self.directed_graph_backup = self.graph.copy()
            self.graph = nx.Graph(self.graph)
            self.is_directed = False

        self.update_layout()
        self.reset_steps()

        self.draw_graph(
            title=f"{self.tr('editable_graph')} | {self.tr('algorithm')}: {self.selected_algorithm}",
            calculation_text=self.tr("graph_type_changed", type=label)
        )

    def update_layout(self):
        if len(self.graph.nodes()) > 0:
            old_pos = self.pos if self.pos else None
            self.pos = nx.spring_layout(self.graph, pos=old_pos, seed=42)
        else:
            self.pos = {}

    def reset_steps(self):
        self.steps = []
        self.current_step = 0

    def get_algorithm_complexity(self):
        complexities = {
            "Dijkstra": (
                f"{self.tr('time_complexity')}: O((V + E) log V)\n"
                f"{self.tr('space_complexity')}: O(V)"
            ),

            "Bellman-Ford": (
                f"{self.tr('time_complexity')}: O(V · E)\n"
                f"{self.tr('space_complexity')}: O(V)"
            ),

            "Kahn": (
                f"{self.tr('time_complexity')}: O(V + E)\n"
                f"{self.tr('space_complexity')}: O(V)"
            ),

            "Tarjan": (
                f"{self.tr('time_complexity')}: O(V + E)\n"
                f"{self.tr('space_complexity')}: O(V)"
            ),

            "Kosaraju": (
                f"{self.tr('time_complexity')}: O(V + E)\n"
                f"{self.tr('space_complexity')}: O(V)"
            ),

            "Prim": (
                f"{self.tr('time_complexity')}: O(E log V)\n"
                f"{self.tr('space_complexity')}: O(V)"
            )
        }

        return complexities.get(self.selected_algorithm, "")


    def get_comparison_pair(self, algorithm=None):
        pairs = {
            "Dijkstra": "Bellman-Ford",
            "Bellman-Ford": "Dijkstra",
            "Tarjan": "Kosaraju",
            "Kosaraju": "Tarjan"
        }

        algorithm = algorithm or self.selected_algorithm
        return pairs.get(algorithm)

    def get_graph_info(self):
        V = len(self.graph.nodes())
        E = len(self.graph.edges())

        return self.tr("graph_info", v=V, e=E)

    def require_graph_type(self, required_type, algorithm_name):
        if required_type == "Directed" and not self.is_directed:
            self.draw_graph(
                title=self.tr("input_error"),
                calculation_text=self.tr(
                    "requires_directed",
                    algorithm=algorithm_name
                )
            )
            return False

        if required_type == "Undirected" and self.is_directed:
            self.draw_graph(
                title=self.tr("input_error"),
                calculation_text=self.tr(
                    "requires_undirected",
                    algorithm=algorithm_name
                )
            )
            return False

        return True

    def compare_algorithms(self, event):
        if not self.get_comparison_pair(self.selected_algorithm):
            self.draw_graph(
                title=self.tr("comparison"),
                calculation_text=self.tr("no_comparison")
            )
            return

        self.ax_table.clear()
        self.ax_table.axis("off")

        alg1 = self.selected_algorithm
        alg2 = self.get_comparison_pair(alg1)

        V = len(self.graph.nodes())
        E = len(self.graph.edges())

        comparison_data = []

        if {alg1, alg2} == {"Dijkstra", "Bellman-Ford"}:
            has_negative = any(
                data.get("weight", 1) < 0
                for _, _, data in self.graph.edges(data=True)
            )

            if has_negative:
                best = "Bellman-Ford"
                reason = self.tr("negative_weights")
            else:
                best = "Dijkstra"
                reason = self.tr("non_negative_fast")

            comparison_data = [
                [
                    "Dijkstra",
                    self.tr("shortest_path"),
                    self.tr("no_negative_weights"),
                    "O((V + E) log V)",
                    "O(V)",
                    self.tr("best") if best == "Dijkstra" else self.tr("not_optimal")
                ],

                [
                    "Bellman-Ford",
                    self.tr("shortest_path"),
                    self.tr("allows_negative"),
                    "O(V · E)",
                    "O(V)",
                    self.tr("best") if best == "Bellman-Ford" else self.tr("not_optimal")
                ]
            ]

        elif {alg1, alg2} == {"Tarjan", "Kosaraju"}:
            best = "Tarjan"
            reason = self.tr("tarjan_reason")

            comparison_data = [
                [
                    "Tarjan",
                    self.tr("scc"),
                    self.tr("directed_graph"),
                    "O(V + E)",
                    "O(V)",
                    self.tr("best")
                ],

                [
                    "Kosaraju",
                    self.tr("scc"),
                    self.tr("directed_graph"),
                    "O(V + E)",
                    "O(V)",
                    self.tr("good_two_passes")
                ]
            ]

        else:
            self.draw_graph(
                title=self.tr("comparison"),
                calculation_text=self.tr("logical_pair")
            )
            return

        table = self.ax_table.table(
            cellText=comparison_data,
            colLabels=[
                self.tr("algorithm"),
                self.tr("purpose"),
                self.tr("condition"),
                self.tr("time"),
                self.tr("space"),
                self.tr("result")
            ],
            cellLoc="center",
            colWidths=[0.10, 0.10, 0.18, 0.10, 0.10, 0.22],
            bbox=[-0.05, 0.4, 2.10, 0.2]
        )

        table.auto_set_font_size(False)
        table.set_fontsize(9)
        table.scale(2.5, 3.5)

        header_color = "#5e78a0ff"

        for col in range(10):
            if (0, col) in table.get_celld():

                table[(0, col)].set_facecolor(header_color)

                table[(0, col)].set_text_props(
                    color="white",
                    weight="bold"
                )

        for row_index, row in enumerate(comparison_data, start=1):
            result = row[-1]

            if self.tr("best") in result:
                color = (0.6, 1.0, 0.6, 0.45)   # transparent green
            else:
                color = (1.0, 0.6, 0.6, 0.45)   # transparent red

            for col_index in range(len(row)):
                table[(row_index, col_index)].set_facecolor(color)

                

        self.ax_table.text(
            0,
            0.08,
            (
                f"{self.tr('graph_info', v=V, e=E)}\n"
                f"{self.tr('optimal_choice')}: {best}\n"
                f"{self.tr('reason')}: {reason}"
            ),
            fontsize=13,
            fontweight="bold",
            color="darkgreen",
            transform=self.ax_table.transAxes
        )

        plt.draw()

    def record_step(
        self,
        current,
        distances,
        previous,
        visited,
        calculation_text="",
        shortest_path_edges=None,
        indices=None,
        lowlink=None,
        stack_state=None
    ):
        self.steps.append({
            "current": current,
            "distances": copy.deepcopy(distances),
            "previous": copy.deepcopy(previous),
            "visited": copy.deepcopy(visited),
            "calculation_text": calculation_text,
            "shortest_path_edges": copy.deepcopy(shortest_path_edges),
            "indices": copy.deepcopy(indices),
            "lowlink": copy.deepcopy(lowlink),
            "stack_state": copy.deepcopy(stack_state)
        })

    def show_step(self, index):
        if not self.steps:
            self.draw_graph(
                title=f"{self.tr('editable_graph')} | {self.tr('algorithm')}: {self.selected_algorithm}"
            )
            return

        step = self.steps[index]

        step_word = self.tr("step")

        self.draw_graph(
            current=step["current"],
            visited=step["visited"],
            distances=step["distances"],
            previous=step["previous"],
            calculation_text=step["calculation_text"],
            shortest_path_edges=step["shortest_path_edges"],
            indices=step.get("indices"),
            lowlink=step.get("lowlink"),
            stack_state=step.get("stack_state"),
            title=f"{self.selected_algorithm} | {step_word} {index + 1} / {len(self.steps)}"
        )

    def next_step(self, event):
        if self.current_step < len(self.steps) - 1:
            self.current_step += 1
            self.show_step(self.current_step)

    def prev_step(self, event):
        if self.current_step > 0:
            self.current_step -= 1
            self.show_step(self.current_step)

    def toggle_drag_mode(self, event):
        self.drag_mode = not self.drag_mode
        mode_text = self.tr("on") if self.drag_mode else self.tr("off")

        if self.steps:
            self.show_step(self.current_step)
            self.ax_table.text(
                0,
                0.02,
                self.tr("move_mode", mode=mode_text),
                fontsize=13,
                fontweight="bold",
                color="darkred",
                transform=self.ax_table.transAxes
            )
            plt.draw()
        else:
            self.draw_graph(
                title=f"{self.tr('editable_graph')} | {self.tr('algorithm')}: {self.selected_algorithm}",
                calculation_text=self.tr("move_mode", mode=mode_text)
            )

    def get_node_at_position(self, event):
        if event.inaxes != self.ax_graph or event.xdata is None or event.ydata is None:
            return None

        for node, (x, y) in self.pos.items():
            dx = event.xdata - x
            dy = event.ydata - y
            distance = (dx ** 2 + dy ** 2) ** 0.5
            if distance < self.drag_threshold:
                return node
        return None

    def on_press(self, event):
        if not self.drag_mode:
            return
        node = self.get_node_at_position(event)
        if node is not None:
            self.dragged_node = node

    def on_motion(self, event):
        if not self.drag_mode or self.dragged_node is None:
            return
        if event.inaxes != self.ax_graph or event.xdata is None or event.ydata is None:
            return

        self.pos[self.dragged_node] = (event.xdata, event.ydata)

        if self.steps:
            step = self.steps[self.current_step]
            step_word = self.tr("step")

            self.draw_graph(
                current=step["current"],
                visited=step["visited"],
                distances=step["distances"],
                previous=step["previous"],
                calculation_text=step["calculation_text"],
                shortest_path_edges=step["shortest_path_edges"],
                indices=step.get("indices"),
                lowlink=step.get("lowlink"),
                stack_state=step.get("stack_state"),
                title=f"{self.selected_algorithm} | {step_word} {self.current_step + 1} / {len(self.steps)}"
            )
        else:
            self.draw_graph(
                title=f"{self.tr('editable_graph')} | {self.tr('algorithm')}: {self.selected_algorithm}",
                calculation_text=self.tr("dragging")
            )

    def on_release(self, event):
        if not self.drag_mode:
            return
        self.dragged_node = None

    def add_vertex_from_input(self, event):
        vertex = self.tb_vertex.text.strip()

        if not vertex:
            self.draw_graph(
                title=self.tr("input_error"),
                calculation_text=self.tr("please_enter_vertex")
            )
            return

        if vertex in self.graph.nodes():
            self.draw_graph(
                title=self.tr("vertex_exists"),
                calculation_text=self.tr("vertex_already_exists", vertex=vertex)
            )
            return

        self.graph.add_node(vertex)
        self.update_layout()
        self.reset_steps()

        self.draw_graph(
            title=f"{self.tr('editable_graph')} | {self.tr('algorithm')}: {self.selected_algorithm}",
            calculation_text=self.tr("added_vertex", vertex=vertex)
        )

    def delete_vertex_from_input(self, event):
        vertex = self.tb_vertex.text.strip()

        if not vertex:
            self.draw_graph(
                title=self.tr("input_error"),
                calculation_text=self.tr("please_enter_vertex_delete")
            )
            return

        if vertex not in self.graph.nodes():
            self.draw_graph(
                title=self.tr("delete_error"),
                calculation_text=self.tr("vertex_not_exist", vertex=vertex)
            )
            return

        self.graph.remove_node(vertex)
        self.update_layout()
        self.reset_steps()

        self.draw_graph(
            title=f"{self.tr('editable_graph')} | {self.tr('algorithm')}: {self.selected_algorithm}",
            calculation_text=self.tr("deleted_vertex", vertex=vertex)
        )

    def add_edge_from_input(self, event):
        start = self.tb_start.text.strip()
        end = self.tb_end.text.strip()
        weight_text = self.tb_weight.text.strip()

        if not start or not end:
            self.draw_graph(
                title=self.tr("input_error"),
                calculation_text=self.tr("please_enter_start_end")
            )
            return

        try:
            weight = int(weight_text) if weight_text else 1
        except ValueError:
            self.draw_graph(
                title=self.tr("input_error"),
                calculation_text=self.tr("weight_integer")
            )
            return

        if start not in self.graph.nodes():
            self.graph.add_node(start)
        if end not in self.graph.nodes():
            self.graph.add_node(end)

        self.graph.add_edge(start, end, weight=weight)
        self.update_layout()
        self.reset_steps()

        self.draw_graph(
            title=f"{self.tr('editable_graph')} | {self.tr('algorithm')}: {self.selected_algorithm}",
            calculation_text=self.tr("added_edge", start=start, end=end, weight=weight)
        )

    def delete_edge_from_input(self, event):
        start = self.tb_start.text.strip()
        end = self.tb_end.text.strip()

        if not start or not end:
            self.draw_graph(
                title=self.tr("input_error"),
                calculation_text=self.tr("please_enter_start_end_delete")
            )
            return

        if not self.graph.has_edge(start, end):
            self.draw_graph(
                title=self.tr("delete_error"),
                calculation_text=self.tr("edge_not_exist", start=start, end=end)
            )
            return

        self.graph.remove_edge(start, end)
        self.update_layout()
        self.reset_steps()

        self.draw_graph(
            title=f"{self.tr('editable_graph')} | {self.tr('algorithm')}: {self.selected_algorithm}",
            calculation_text=self.tr("deleted_edge", start=start, end=end)
        )

    def run_selected_algorithm(self, event):
        if self.selected_algorithm == "Dijkstra":
            self.run_dijkstra_from_input()
        elif self.selected_algorithm == "Bellman-Ford":
            self.run_bellman_ford_from_input()
        elif self.selected_algorithm == "Kahn":
            self.run_kahn_from_input()
        elif self.selected_algorithm == "Tarjan":
            self.run_tarjan_from_input()
        elif self.selected_algorithm == "Kosaraju":
            self.run_kosaraju_from_input()
        elif self.selected_algorithm == "Prim":
            self.run_prim_from_input()
        else:
            self.reset_steps()
            self.draw_graph(
                title=f"{self.tr('algorithm')}: {self.selected_algorithm}",
                calculation_text=self.tr(
                    "not_implemented",
                    algorithm=self.selected_algorithm
                )
            )

    def run_dijkstra_from_input(self):
        start = self.tb_run_start.text.strip()
        
        if len(self.graph.nodes()) == 0:
            self.draw_graph(
                title=self.tr("input_error"),
                calculation_text=self.tr("graph_empty_add")
            )
            return
        

        if not start:
            self.draw_graph(
                title=self.tr("input_error"),
                calculation_text=self.tr("please_enter_vertex")
            )
            return

        if start not in self.graph.nodes():
            self.draw_graph(
                title=self.tr("input_error"),
                calculation_text=self.tr("vertex_not_exist", vertex=start)
            )
            return
        
        for u, v, data in self.graph.edges(data=True):
            if data.get("weight", 1) < 0:
                self.draw_graph(
                    title=self.tr("input_error"),
                    calculation_text=self.tr(
                        "dijkstra_negative",
                        u=u,
                        v=v,
                        weight=data.get("weight")
                    )
                )
                return

        self.reset_steps()

        distances, previous = dijkstra(self.graph, start, self)

        unreachable = [node for node, dist in distances.items() if dist == float("inf")]
        unreachable_text = (
            "\n" + self.tr(
                "unreachable_vertices",
                vertices=", ".join(unreachable)
            )
            if unreachable else ""
        )

        shortest_tree_edges = []
        for node, parent in previous.items():
            if parent is not None:
                shortest_tree_edges.append((parent, node))

        self.record_step(
            current=None,
            distances=distances,
            previous=previous,
            visited=set(self.graph.nodes()),
            calculation_text=(
                f"{self.tr('dijkstra_completed', start=start)}"
                f"{unreachable_text}\n\n"
                f"{self.get_graph_info()}\n"
                f"{self.get_algorithm_complexity()}"
            ),
            shortest_path_edges=shortest_tree_edges
        )
        self.last_run_algorithm = "Dijkstra"
        self.compare_target_algorithm = self.get_comparison_pair("Dijkstra")

        self.show_step(0)

    def run_bellman_ford_from_input(self):
        start = self.tb_run_start.text.strip()

        if len(self.graph.nodes()) == 0:
            self.draw_graph(
                title=self.tr("input_error"),
                calculation_text=self.tr("graph_empty_add")
            )
            return    

        if not start:
            self.draw_graph(
                title=self.tr("input_error"),
                calculation_text=self.tr("please_enter_vertex")
            )
            return

        if start not in self.graph.nodes():
            self.draw_graph(
                title=self.tr("input_error"),
                calculation_text=self.tr("vertex_not_exist", vertex=start)
            )
            return

        self.reset_steps()

        distances, previous, has_negative_cycle = bellman_ford(self.graph, start, self)

        unreachable = [node for node, dist in distances.items() if dist == float("inf")]
        unreachable_text = (
            "\n" + self.tr(
                "unreachable_vertices",
                vertices=", ".join(unreachable)
            )
            if unreachable else ""
        )

        if has_negative_cycle:
            self.record_step(
                current=None,
                distances=distances,
                previous=previous,
                visited=set(),
                calculation_text=(
                    f"{self.tr('bellman_completed', start=start)}"
                    f"{unreachable_text}\n\n"
                    f"{self.get_graph_info()}\n"
                    f"{self.get_algorithm_complexity()}"
                ),
                shortest_path_edges=None
            )
        else:
            shortest_tree_edges = []
            for node, parent in previous.items():
                if parent is not None:
                    shortest_tree_edges.append((parent, node))

            self.record_step(
                current=None,
                distances=distances,
                previous=previous,
                visited=set(self.graph.nodes()),
                calculation_text=(
                    f"{self.tr('bellman_completed', start=start)}\n\n"
                    f"{self.get_graph_info()}\n"
                    f"{self.get_algorithm_complexity()}"
                ),
                shortest_path_edges=shortest_tree_edges
            )
        self.last_run_algorithm = "Bellman-Ford"
        self.compare_target_algorithm = self.get_comparison_pair("Bellman-Ford")
        
        self.show_step(0)

    def run_kahn_from_input(self):
        if not self.require_graph_type("Directed", "Kahn algorithm"):
            return
        
        self.reset_steps()

        topological_order, has_cycle = kahn_algorithm(self.graph, self)

        if has_cycle:
            self.record_step(
                current=None,
                distances=None,
                previous=None,
                visited=set(),
                calculation_text=(
                    self.tr("topological_cycle") + "\n\n"
                    f"{self.get_graph_info()}\n"
                    f"{self.get_algorithm_complexity()}"
                ),
                shortest_path_edges=None
            )
        else:
            self.record_step(
                current=None,
                distances=None,
                previous=None,
                visited=set(topological_order),
                calculation_text=(
                    self.tr("topological_order", order=" → ".join(topological_order)) + "\n\n"
                    f"{self.get_graph_info()}\n"
                    f"{self.get_algorithm_complexity()}"
                ),
                shortest_path_edges=None
            )

        self.show_step(0)

    def run_tarjan_from_input(self):
        if not self.require_graph_type("Directed", "Tarjan algorithm"):
            return

        self.reset_steps()

        components, indices, lowlink, final_stack = tarjan_algorithm(self.graph, self)

        components_text = []
        for i, comp in enumerate(components, start=1):
            components_text.append(f"C{i}: " + ", ".join(comp))

        final_text = (
            self.tr(
                "scc_result",
                components=" | ".join(components_text)
            )
            + "\n\n"
            + self.get_graph_info()
            + "\n"
            + self.get_algorithm_complexity()
        )
        self.record_step(
            current=None,
            distances=None,
            previous=None,
            visited=set(),
            calculation_text=final_text,
            shortest_path_edges=None,
            indices=indices,
            lowlink=lowlink,
            stack_state=final_stack
        )
        self.last_run_algorithm = "Tarjan"
        self.compare_target_algorithm = self.get_comparison_pair("Tarjan") 
        
        self.show_step(0)

    def run_kosaraju_from_input(self):
        if not self.require_graph_type("Directed", "Kosaraju algorithm"):
            return
        
        self.reset_steps()

        components, visited_order, transposed_nodes = kosaraju_algorithm(self.graph, self)

        components_text = []
        for i, comp in enumerate(components, start=1):
            components_text.append(f"C{i}: " + ", ".join(comp))

        final_text = (
            self.tr(
                "scc_result",
                components=" | ".join(components_text)
            )
            + "\n\n"
            + self.get_graph_info()
            + "\n"
            + self.get_algorithm_complexity()
        )

        self.record_step(
            current=None,
            distances=None,
            previous=None,
            visited=set(),
            calculation_text=final_text,
            shortest_path_edges=None,
            indices={"Order": visited_order},
            lowlink={"Transposed": transposed_nodes},
            stack_state=[]
        )
        self.last_run_algorithm = "Kosaraju"
        self.compare_target_algorithm = self.get_comparison_pair("Kosaraju")
        
        self.show_step(0)

    def run_prim_from_input(self):
        if not self.require_graph_type("Undirected", "Prim algorithm"):
            return

        start = self.tb_run_start.text.strip()

        if not start:
            self.draw_graph(
                title=self.tr("input_error"),
                calculation_text=self.tr("please_enter_vertex")
            )
            return

        if start not in self.graph.nodes():
            self.draw_graph(
                title=self.tr("input_error"),
                calculation_text=self.tr("vertex_not_exist", vertex=start)
            )
            return

        self.reset_steps()

        mst_edges, total_weight, visited, is_disconnected = prim_algorithm(
            self.graph,
            start,
            self
        )

        if is_disconnected:
            self.record_step(
                current=None,
                distances=None,
                previous=None,
                visited=visited,
                calculation_text=self.tr("prim_disconnected"),
                shortest_path_edges=mst_edges
            )
            self.show_step(0)
            return

        self.record_step(
            current=None,
            distances=None,
            previous=None,
            visited=set(self.graph.nodes()),
            calculation_text=(
                self.tr("prim_completed", weight=total_weight) + "\n\n"
                f"{self.get_graph_info()}\n"
                f"{self.get_algorithm_complexity()}"
            ),
            shortest_path_edges=mst_edges
        )

        self.show_step(0)

    def clear_graph(self, event):
        self.graph.clear()
        self.update_layout()
        self.reset_steps()
        self.draw_graph(
            title=f"{self.tr('editable_graph')} | {self.tr('algorithm')}: {self.selected_algorithm}",
            calculation_text=self.tr("graph_cleared")
        )

    def draw_graph(
        self,
        visited=None,
        current=None,
        shortest_path_edges=None,
        distances=None,
        previous=None,
        calculation_text="",
        title=None,
        indices=None,
        lowlink=None,
        stack_state=None
    ):
        self.ax_graph.clear()
        self.ax_table.clear()
        panel_color = "#e8eef8"
        panel_border = "#9aa9c2"

        self.ax_graph.set_facecolor(panel_color)
        self.ax_table.set_facecolor(panel_color)

        self.ax_graph.patch.set_visible(True)
        self.ax_table.patch.set_visible(True)

        self.ax_graph.patch.set_edgecolor(panel_border)
        self.ax_graph.patch.set_linewidth(2)

        self.ax_table.patch.set_edgecolor(panel_border)
        self.ax_table.patch.set_linewidth(2)

        if title is None:
            title = self.tr("editable_graph")

        self.ax_graph.set_title(
            title,
            fontsize=16,
            fontweight="bold",
            color="#111827",
            pad=18
        )

        if len(self.graph.nodes()) == 0:
            self.ax_graph.text(
                0.5, 0.5, self.tr("graph_empty"),
                ha="center", va="center", fontsize=16
            )
            self.ax_graph.axis("off")

            self.ax_table.axis("off")
            self.ax_table.text(
                0, 0.5, calculation_text,
                fontsize=11, color="blue",
                transform=self.ax_table.transAxes
            )
            plt.draw()
            return

        edge_labels = nx.get_edge_attributes(self.graph, "weight")

        node_colors = []
        for node in self.graph.nodes():
            if node == current:
                node_colors.append("#cc8e2bff")
            elif visited and node in visited:
                node_colors.append("#387247ff")
            else:
                node_colors.append("#5e78a0ff")

        edge_colors = []
        edge_widths = []

        for edge in self.graph.edges():
            if shortest_path_edges and edge in shortest_path_edges:
                edge_colors.append("#940b0bff")
                edge_widths.append(3)
            else:
                edge_colors.append("black")
                edge_widths.append(1.5)

        nx.draw(
            self.graph,
            self.pos,
            ax=self.ax_graph,
            with_labels=True,
            node_color=node_colors,
            edge_color=edge_colors,
            width=edge_widths,
            node_size=1800,
            font_color="white",
            font_weight="bold",
            font_size=12,
            arrows=self.is_directed
        )

        nx.draw_networkx_edge_labels(
            self.graph,
            self.pos,
            edge_labels=edge_labels,
            ax=self.ax_graph
        )

        self.ax_table.axis("off")

        if self.selected_algorithm == "Tarjan" and indices is not None and lowlink is not None:
            table_data = []
            stack_set = set(stack_state) if stack_state else set()

            for node in self.graph.nodes():
                idx_value = indices.get(node, "-")
                low_value = lowlink.get(node, "-")
                on_stack_value = self.tr("yes") if node in stack_set else self.tr("no")
                table_data.append([node, idx_value, low_value, on_stack_value])

            table = self.ax_table.table(
                cellText=table_data,
                colLabels=[self.tr("vertex"), self.tr("index"), self.tr("lowlink"), self.tr("on_stack")],
                cellLoc="center",
                loc="center"
            )

            table.auto_set_font_size(False)
            table.set_fontsize(12)
            table.scale(1.2, 2)
            table._bbox = [0.3, 0.36, 1.3, 0.3]

            header_color = "#5e78a0ff"

            for col in range(10):
                if (0, col) in table.get_celld():

                    table[(0, col)].set_facecolor(header_color)

                    table[(0, col)].set_text_props(
                        color="white",
                        weight="bold"
                    )

            stack_text = (
                ", ".join(stack_state)
                if stack_state
                else self.tr("empty")
            )
            self.ax_table.text(
                0,
                0.05,
                self.tr("current_stack", stack=stack_text),
                fontsize=13,
                fontweight="bold",
                color="darkred",
                transform=self.ax_table.transAxes
            )

        elif self.selected_algorithm == "Kosaraju" and indices is not None:
            order_list = indices.get("Order", [])
            transposed_list = lowlink.get("Transposed", []) if lowlink else []

            table_data = []
            max_len = max(len(order_list), len(transposed_list), len(self.graph.nodes()))
            graph_nodes = list(self.graph.nodes())

            for i in range(max_len):
                vertex_value = graph_nodes[i] if i < len(graph_nodes) else ""
                order_value = order_list[i] if i < len(order_list) else ""
                transposed_value = transposed_list[i] if i < len(transposed_list) else ""
                table_data.append([vertex_value, order_value, transposed_value])

            table = self.ax_table.table(
                cellText=table_data,
                colLabels=[self.tr("vertex"), self.tr("finish_order"), self.tr("transpose_dfs")],
                cellLoc="center",
                loc="center"
            )

            table.auto_set_font_size(False)
            table.set_fontsize(12)
            table.scale(1.2, 2)
            table._bbox = [0.3, 0.36, 1.3, 0.3]

            header_color = "#5e78a0ff"

            for col in range(10):
                if (0, col) in table.get_celld():

                    table[(0, col)].set_facecolor(header_color)

                    table[(0, col)].set_text_props(
                        color="white",
                        weight="bold"
                    )

        elif distances is not None and previous is not None:
            table_data = []
            for node in self.graph.nodes():
                dist_value = distances.get(node, float("inf"))
                if dist_value == float("inf"):
                    dist_value = "∞"

                prev_value = previous.get(node, None)
                if prev_value is None:
                    prev_value = "-"

                table_data.append([node, dist_value, prev_value])

            table = self.ax_table.table(
                cellText=table_data,
                colLabels=[self.tr("vertex"), self.tr("distance"), self.tr("parent")],
                cellLoc="center",
                loc="center"
            )

            table.auto_set_font_size(False)
            table.set_fontsize(12)
            table.scale(1.2, 2)
            table._bbox = [0.3, 0.36, 1.3, 0.3]

            header_color = "#5e78a0ff"

            for col in range(10):
                if (0, col) in table.get_celld():

                    table[(0, col)].set_facecolor(header_color)

                    table[(0, col)].set_text_props(
                        color="white",
                        weight="bold"
                    )

        elif len(self.graph.nodes()) > 0:
            table_data = [[node] for node in self.graph.nodes()]

            table = self.ax_table.table(
                cellText=table_data,
                colLabels=[self.tr("vertex")],
                cellLoc="center",
                loc="center"
            )

            table.auto_set_font_size(False)
            table.set_fontsize(12)
            table.scale(1.2, 2)
            table._bbox = [0.3, 0.36, 1.3, 0.3]

            table[(0, 0)].set_facecolor("#5e78a0ff")

            table[(0, 0)].set_text_props(
                color="white",
                weight="bold"
            )

        calculation_text = str(calculation_text)
        calculation_text = calculation_text.replace("\\n", "\n")

        self.ax_table.text(
            0,
            0.15,
            calculation_text,
            fontsize=13,
            fontweight="bold",
            color="#334155",
            transform=self.ax_table.transAxes
        )

        plt.draw()