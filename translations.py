LANGUAGES = {
    "English": {
        "editable_graph": "Editable Graph",
        "algorithm": "Algorithm",
        "vertex": "Vertex",
        "add_vertex": "Add Vertex",
        "delete_vertex": "Delete Vertex",
        "start": "Start",
        "end": "End",
        "weight": "Weight",
        "add_edge": "Add Edge",
        "delete_edge": "Delete Edge",
        "run_from": "Run from",
        "run": "Run",
        "compare": "Compare",
        "prev": "Prev",
        "next": "Next",
        "clear": "Clear",
        "move_vertex": "Move Vertex",

        "input_error": "Input Error",
        "vertex_exists": "Vertex Exists",
        "delete_error": "Delete Error",
        "graph_empty": "Graph is empty",
        "graph_empty_add": "Graph is empty. Please add vertices and edges first.",

        "please_enter_vertex": "Please enter a vertex name.",
        "please_enter_vertex_delete": "Please enter a vertex name to delete.",
        "vertex_already_exists": "Vertex '{vertex}' already exists.",
        "vertex_not_exist": "Vertex '{vertex}' does not exist.",
        "please_enter_start_end": "Please enter both Start and End vertices.",
        "please_enter_start_end_delete": "Please enter Start and End vertices to delete an edge.",
        "weight_integer": "Weight must be an integer.",
        "edge_not_exist": "Edge {start} → {end} does not exist.",

        "added_vertex": "Added vertex: {vertex}",
        "deleted_vertex": "Deleted vertex: {vertex}",
        "added_edge": "Added edge: {start} → {end}, weight = {weight}",
        "deleted_edge": "Deleted edge: {start} → {end}",

        "move_mode": "Move Vertex mode: {mode}",
        "dragging": "Dragging vertex...",
        "graph_cleared": "The graph has been cleared.",

        "language": "Language",
        "english": "English",
        "armenian": "Հայերեն",
        "on": "ON",
        "off": "OFF",

        "distance": "Distance",
        "parent": "Parent",
        "index": "Index",
        "lowlink": "Lowlink",
        "on_stack": "On Stack",
        "yes": "Yes",
        "no": "No",
        "current_stack": "Current stack: {stack}",
        "finish_order": "Finish Order",
        "transpose_dfs": "Transpose DFS",

        "dijkstra_negative": (
            "Dijkstra cannot be used with negative edge weights.\n"
            "Negative edge found: {u} → {v}, weight = {weight}\n\n"
            "Please use Bellman-Ford instead."
        ),

        "topological_cycle": "Kahn algorithm detected a cycle. Topological sort is not possible.",
        "topological_order": "Topological order: {order}",
        "scc_result": "Strongly connected components: {components}",

        "prim_disconnected": (
            "Prim algorithm cannot build a full MST because the graph is disconnected.\n"
            "It built a spanning tree only for the connected component of the start vertex."
        ),

        "prim_completed": "Prim completed. Total MST weight = {weight}",

        "completed_from": "{algorithm} completed from start vertex: {start}",
        "unreachable_vertices": "Unreachable vertices: {vertices}",

        "graph_info": "V = {v}, E = {e}",
        "graph_type_changed": "Graph type changed to {type}",
        "graph_type_auto": "Graph type automatically adjusted for {algorithm}.",

        "time_complexity": "Time Complexity",
        "space_complexity": "Space Complexity",

        "comparison": "Comparison",
        "no_comparison": "No comparable algorithm for the selected algorithm.",
        "logical_pair": "This algorithm does not have a logical comparison pair.",

        "optimal_choice": "Optimal choice",
        "reason": "Reason",

        "best": "Best",
        "not_optimal": "Not optimal",
        "good_two_passes": "Good, but uses two DFS passes",

        "shortest_path": "Shortest path",
        "allows_negative": "Allows negative weights",
        "non_negative_fast": "All weights are non-negative and Dijkstra is faster",
        "negative_weights": "Graph has negative edge weights",

        "scc": "SCC",
        "directed_graph": "Directed graph",

        "requires_directed": "{algorithm} requires a directed graph.",
        "requires_undirected": "{algorithm} requires an undirected graph.",

        "dijkstra_completed": "Dijkstra completed from start vertex: {start}",
        "bellman_completed": "Bellman-Ford completed from start vertex: {start}",

        "step": "Step",
        "empty": "Empty",

        "not_implemented": "{algorithm} is not implemented yet.",

        "processing_node": "Processing node {node}",

        "selected_vertex": "Selected vertex {vertex}",

        "removed_edge": "Removed edge {u} → {v}. New in-degree({v}) = {degree}",

        "visit_vertex": "Visit vertex {vertex}: index={index}, lowlink={lowlink}, stack=[{stack}]",

        "tree_edge": "Tree edge {u} → {v}. Visiting {v}.",

        "back_to_vertex": "Back to {u} from {v}: lowlink({u}) updated to {lowlink}",

        "back_edge": "Back edge {u} → {v}: lowlink({u}) updated to {lowlink}",

        "found_component": "Found strongly connected component: {component}",

        "first_dfs": "First DFS pass: visiting {vertex}",

        "finished_vertex": "Finished {vertex}. Added to finish order.",

        "graph_transposed": "Graph transposed. Starting second DFS pass.",

        "second_dfs": "Second DFS pass on transposed graph: visiting {vertex}",

        "starting_vertex": "Starting from vertex {vertex}",

        "added_mst_edge": "Added edge {u} — {v} with weight {weight}",

        "iteration_started": "Iteration {iteration} started",

        "no_updates": "No updates in iteration {iteration}. Algorithm stops early.",

        "negative_cycle": "Negative cycle detected on edge {u} → {v}",
        "graph_disconnected": "Graph is disconnected. MST could not include all vertices.",

        "purpose": "Purpose",
        "condition": "Condition",
        "time": "Time",
        "space": "Space",
        "result": "Result",
        "no_negative_weights": "No negative weights",

        "tarjan_reason": "Both are O(V + E), but Tarjan uses one DFS pass",

        "initial_zero_indegree": "Initial zero in-degree vertices: {vertices}",
        "added_to_topological": "Selected vertex {vertex} and added it to topological order",
        "vertex_added_queue": "Vertex {vertex} now has in-degree 0 and is added to the queue",

        "update": "Update",
        "skip": "Skip"
    },

    "Armenian": {
        "editable_graph": "Խմբագրվող գրաֆ",
        "algorithm": "Ալգորիթմ",
        "vertex": "Գագաթ",
        "add_vertex": "Ավելացնել գագաթ",
        "delete_vertex": "Ջնջել գագաթ",
        "start": "Սկիզբ",
        "end": "Վերջ",
        "weight": "Կշիռ",
        "add_edge": "Ավելացնել կող",
        "delete_edge": "Ջնջել կող",
        "run_from": "Սկսել",
        "run": "Գործարկել",
        "compare": "Համեմատել",
        "prev": "Հետ",
        "next": "Առաջ",
        "clear": "Մաքրել",
        "move_vertex": "Գագաթի տեղափոխում",

        "input_error": "Մուտքագրման սխալ",
        "vertex_exists": "Գագաթը գոյություն ունի",
        "delete_error": "Ջնջման սխալ",
        "graph_empty": "Գրաֆը դատարկ է",
        "graph_empty_add": "Գրաֆը դատարկ է։ Նախ ավելացրեք գագաթներ և կողեր։",

        "please_enter_vertex": "Մուտքագրեք գագաթի անունը։",
        "please_enter_vertex_delete": "Մուտքագրեք ջնջվող գագաթի անունը։",
        "vertex_already_exists": "«{vertex}» գագաթը արդեն գոյություն ունի։",
        "vertex_not_exist": "«{vertex}» գագաթը գոյություն չունի։",
        "please_enter_start_end": "Մուտքագրեք սկզբի և վերջի գագաթները։",
        "please_enter_start_end_delete": "Մուտքագրեք սկզբի և վերջի գագաթները կողը ջնջելու համար։",
        "weight_integer": "Կշիռը պետք է լինի ամբողջ թիվ։",
        "edge_not_exist": "{start} → {end} կողը գոյություն չունի։",

        "added_vertex": "Ավելացվեց գագաթը՝ {vertex}",
        "deleted_vertex": "Ջնջվեց գագաթը՝ {vertex}",
        "added_edge": "Ավելացվեց կողը՝ {start} → {end}, կշիռ = {weight}",
        "deleted_edge": "Ջնջվեց կողը՝ {start} → {end}",

        "move_mode": "Գագաթի տեղափոխման ռեժիմ՝ {mode}",
        "dragging": "Գագաթը տեղափոխվում է...",
        "graph_cleared": "Գրաֆը մաքրվել է։",

        "language": "Լեզու",
        "english": "English",
        "armenian": "Հայերեն",
        "on": "ՄԻԱՑՎԱԾ",
        "off": "ԱՆՋԱՏՎԱԾ",

        "distance": "Հեռավորություն",
        "parent": "Ծնող",
        "index": "Ինդեքս",
        "lowlink": "Լոուլինկ",
        "on_stack": "Ստեկում է",
        "yes": "Այո",
        "no": "Ոչ",
        "current_stack": "Ընթացիկ ստեկը՝ {stack}",
        "finish_order": "Ավարտման հերթ",
        "transpose_dfs": "Շրջված DFS",

        "dijkstra_negative": (
            "Դաեքստրայի ալգորիթմը չի կարող կիրառվել բացասական կշիռ ունեցող կողերի դեպքում։\n"
            "Գտնվել է բացասական կող՝ {u} → {v}, կշիռ = {weight}\n\n"
            "Խնդրում եմ օգտագործել Բելլման-Ֆորդի ալգորիթմը։"
        ),

        "topological_cycle": "Կահնի ալգորիթմը հայտնաբերեց ցիկլ։ Տոպոլոգիական դասավորություն հնարավոր չէ կառուցել։",
        "topological_order": "Տոպոլոգիական դասավորություն՝ {order}",
        "scc_result": "Ուժեղ կապակցված կոմպոնենտներ՝ {components}",

        "prim_disconnected": (
            "Պրիմի ալգորիթմը չի կարող կառուցել ամբողջական նվազագույն կմախքային ծառ, քանի որ գրաֆը կապակցված չէ։\n"
            "Այն կառուցեց կմախքային ծառ միայն սկզբնական գագաթի կապակցված կոմպոնենտի համար։"
        ),

        "prim_completed": "Պրիմի ալգորիթմն ավարտվեց։ MST-ի ընդհանուր կշիռը = {weight}",

        "completed_from": "{algorithm} ալգորիթմն ավարտվեց սկզբնական գագաթից՝ {start}",
        "unreachable_vertices": "Անհասանելի գագաթներ՝ {vertices}",

        "graph_info": "V = {v}, E = {e}",
        "graph_type_changed": "Գրաֆի տեսակը փոխվեց՝ {type}",
        "graph_type_auto": "Գրաֆի տեսակը ավտոմատ հարմարեցվեց {algorithm} ալգորիթմի համար։",

        "time_complexity": "Ժամանակային բարդություն",
        "space_complexity": "Հիշողության բարդություն",

        "comparison": "Համեմատություն",
        "no_comparison": "Ընտրված ալգորիթմի համար համեմատվող ալգորիթմ չկա։",
        "logical_pair": "Այս ալգորիթմը տրամաբանական համեմատվող զույգ չունի։",

        "optimal_choice": "Օպտիմալ ընտրություն",
        "reason": "Պատճառ",

        "best": "Լավագույն",
        "not_optimal": "Ոչ օպտիմալ",
        "good_two_passes": "Օգտագործում է DFS-ի երկու անցում",

        "shortest_path": "Ամենակարճ ուղի",
        "allows_negative": "Կարելի է բացասական կշիռներ",
        "non_negative_fast": "Բոլոր կշիռները ոչ բացասական են, և Դաեքստրան ավելի արագ է",
        "negative_weights": "Գրաֆը պարունակում է բացասական կշիռներ",

        "scc": "ՈւԿԿ",
        "directed_graph": "Ուղղորդված գրաֆ",

        "requires_directed": "{algorithm} ալգորիթմը պահանջում է ուղղորդված գրաֆ։",
        "requires_undirected": "{algorithm} ալգորիթմը պահանջում է չուղղորդված գրաֆ։",

        "dijkstra_completed": "Դաեքստրայի ալգորիթմն ավարտվեց սկզբնական գագաթից՝ {start}",
        "bellman_completed": "Բելլման-Ֆորդ ալգորիթմն ավարտվեց սկզբնական գագաթից՝ {start}",

        "step": "Քայլ",
        "empty": "Դատարկ",

        "not_implemented": "{algorithm} ալգորիթմը դեռ իրականացված չէ։",

        "processing_node": "Մշակվում է {node} գագաթը",

        "selected_vertex": "Ընտրվեց {vertex} գագաթը",

        "removed_edge": "{u} → {v} կողը հեռացվեց։ Նոր մուտքային աստիճանը ({v}) = {degree}",

        "visit_vertex": "Այցելվեց {vertex} գագաթը․ index={index}, lowlink={lowlink}, stack=[{stack}]",

        "tree_edge": "Ծառային կող {u} → {v}։ Այցելվում է {v} գագաթը։",

        "back_to_vertex": "Վերադարձ {u} գագաթ {v}-ից․ lowlink({u}) = {lowlink}",

        "back_edge": "Հետադարձ կող {u} → {v}․ lowlink({u}) = {lowlink}",

        "found_component": "Գտնվեց ուժեղ կապակցված կոմպոնենտ՝ {component}",

        "first_dfs": "DFS-ի առաջին անցում․ այցելվում է {vertex}",

        "finished_vertex": "{vertex} գագաթն ավարտվեց և ավելացվեց ավարտման հերթին։",

        "graph_transposed": "Գրաֆը շրջվեց։ Սկսվում է DFS-ի երկրորդ անցումը։",

        "second_dfs": "Շրջված գրաֆի DFS-ի երկրորդ անցում․ այցելվում է {vertex}",

        "starting_vertex": "Սկիզբ {vertex} գագաթից",

        "added_mst_edge": "Ավելացվեց {u} — {v} կողը, կշիռ = {weight}",

        "iteration_started": "Սկսվեց {iteration}-րդ իտերացիան",

        "no_updates": "{iteration}-րդ իտերացիայում փոփոխություններ չեղան։ Ալգորիթմը կանգ է առնում։",

        "negative_cycle": "Հայտնաբերվեց բացասական ցիկլ {u} → {v} կողի վրա",
        "graph_disconnected": "Գրաֆը կապակցված չէ։ MST-ն չկարողացավ ներառել բոլոր գագաթները։",

        "purpose": "Նպատակ",
        "condition": "Պայման",
        "time": "Ժամանակ",
        "space": "Հիշողություն",
        "result": "Արդյունք",
        "no_negative_weights": "Բացասական կշիռներ չկան",

        "tarjan_reason": "Երկուսն էլ ունեն O(V + E) բարդություն, բայց Տարժանը օգտագործում է DFS-ի մեկ անցում",

        "initial_zero_indegree": "Սկզբնական զրոյական մուտքային աստիճան ունեցող գագաթներ՝ {vertices}",
        "added_to_topological": "Ընտրվեց {vertex} գագաթը և ավելացվեց տոպոլոգիական դասավորությանը",
        "vertex_added_queue": "«{vertex}» գագաթն այժմ ունի 0 մուտքային աստիճան և ավելացվեց հերթին",

        "update": "Թարմացում",
        "skip": "Բաց թողնել"
    }
}