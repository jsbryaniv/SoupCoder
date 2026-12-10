# Soup Coder — Function Router Motif

Back to the [motifs](../chap10_motifs.md).

Several backends for one task: a single public function routes each call to the chosen engine, and each engine lives
in its own module one level down.


## Route interchangeable backends through a function router

When one task has several interchangeable backends, expose one public function that takes an `engine` argument, route
the call through a router, and keep each backend in its own module in an `engines/` folder below the public function.

**The problem.** The same task often has several backends: a temperature forecast from a simple rule or from a trained
network, a word's lemma from a library, a language model or hand-written rules. Callers want one function and a way to
pick the backend. Written inline, every backend piles into one file, the heavy imports of every backend load even
when only one runs, and the code that picks a backend is repeated wherever one is chosen. The engines also take
options of their own, such as the device a network runs on, which no single signature can list.

**The solution.** Each task has one public function, which takes the shared arguments, an `engine`, and any options
the chosen engine needs. It routes the call through a router: a small class with one method per engine, which imports
that engine's function inside the method and returns it, so a backend loads only when its engine runs. The router
names the output type its engines share, so the type checker checks that every engine returns it and that callers use
the result correctly. Code names an engine by its route method, as in `engine=ForecastRouter.neural`, so a misspelled
engine is an error the type checker catches and a rename updates every use. Configuration names it by the method's
name, as in `"neural"`, and an unknown name fails at once with the list of engines.

**Layout.** The public function sits in the feature's `core.py`, and the engines one level down, in `engines/`:

```
src/weather/forecast/
├── __init__.py
├── core.py              # forecast_temperature and its router
├── validation.py        # checks shared by core.py and the engines
└── engines/
    ├── __init__.py
    ├── persistence.py   # forecast_temperature_persistence
    └── neural/          # an engine large enough for its own folder
        ├── __init__.py
        ├── core.py      # forecast_temperature_neural
        └── network.py   # the network the engine runs
```

- **One module per engine, named for the engine.** An engine is a single file in `engines/` until it needs more,
  such as prompts, a network or rules for each language. Then it becomes a folder, with its function in the folder's
  own `core.py`. Either way, each backend can be read, tested and replaced without touching the others.
- **Imports flow down.** `core.py` imports the engines, and an engine never imports `core.py`. Code that both need,
  such as a check on the output, goes in a sibling module of `core.py`, here `validation.py`, which both import. See
  the [hierarchy of modules](../chap01_overview.md#clear-hierarchy-of-modules).
- **`engines/__init__.py` stays empty.** An `__init__.py` that imported the engines would load every backend the
  moment any one of them is used.
- **Avoid a library's name.** When an engine is named for a library it imports, such as `stanza`, add the task to the
  module name, as in `stanza_lemmas.py`. Run directly, a module named `stanza.py` would import itself in place of the
  library.

**Usage.** Each engine is a function named for the public function plus its engine, as in
`forecast_temperature_neural`, so a search for the public function's name finds every engine. It takes the public
function's shared arguments under the same names, and may add options of its own, keyword-only and with defaults:

```python
# Documentation
"""
Neural Forecast Engine

Forecasts hourly temperatures with a trained network.
"""

# Annotation imports
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import Any, Callable, Dict, Iterable, Iterator, List, Sequence, Set, Tuple


# Forecast with the trained network
def forecast_temperature_neural(temps: List[float], *, n_hours: int, device: str = "cpu") -> List[float]:
    """
    Run the trained network over the recent temperatures.

    --- Arguments ---
    temps
        Hourly temperatures, oldest first.
    n_hours
        Number of hours to forecast.
    device
        Device to run the network on.
    --- Returns ---
        One temperature per forecast hour.
    """

    # Run the network over the recent temperatures
    ...

    # Return output
    return temps_forecast
```

The feature's `core.py` holds the router and the public function. Each route method is two lines: the import and the
return. The router instance is a private constant, and the public function names its default engine in its signature,
so a reader sees it in a hover tooltip. Work every engine needs, such as checking the output, happens once, in the
public function. The output type in the router's brackets runs when the module loads, so its `typing` names are
regular imports (see [Chapter 4](../chap04_structure_files.md)). The file's test runs `check_engines`, which loads every
engine and fails if one no longer accepts the public function's shared arguments.

```python
# Documentation
"""
Temperature Forecast

The public entry point for forecasting a station's temperature. Each forecasting method is an engine in `engines/`;
this file lists them in a router and exposes one function, `forecast_temperature`, that runs the chosen engine.
"""

# Annotation imports
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import Any, Callable, Dict, Iterable, Iterator, List, Sequence, Set, Tuple

# Regular imports
from typing import List

# Local imports
from weather.utils.function_router import EngineChoice, FunctionRouterBase
from weather.forecast.validation import validate_forecast


# Route a forecast engine to its function
class ForecastRouter(FunctionRouterBase[List[float]]):
    """Temperature forecast engines, each loaded only when it runs."""

    # Load the persistence engine
    def persistence(self) -> Callable[..., List[float]]:
        from weather.forecast.engines.persistence import forecast_temperature_persistence
        return forecast_temperature_persistence

    # Load the neural engine
    def neural(self) -> Callable[..., List[float]]:
        from weather.forecast.engines.neural.core import forecast_temperature_neural
        return forecast_temperature_neural


# The router every forecast goes through
_ROUTER = ForecastRouter()


# Forecast a station's temperature for the coming hours
def forecast_temperature(
        temps: List[float],
        *,
        n_hours: int,
        engine: EngineChoice = ForecastRouter.persistence,
        **options: object,
    ) -> List[float]:
    """
    Forecast the hourly temperature from a station's recent temperatures.

    --- Arguments ---
    temps
        Hourly temperatures, oldest first.
    n_hours
        Number of hours to forecast.
    engine
        Engine to forecast with, as its route method or its name.
    options
        Options that only the chosen engine takes.
    --- Returns ---
        One temperature per forecast hour.
    """

    # Run the chosen engine
    temps_forecast = _ROUTER(temps=temps, n_hours=n_hours, engine=engine, **options)

    # Check the engine's output
    validate_forecast(temps=temps_forecast, n_hours=n_hours)

    # Return output
    return temps_forecast


# ------------------------------------
# --- Test
# ------------------------------------

# Define test
def test_file() -> None:
    """Module-level smoke test."""

    # Forecast with the default engine, then with the neural engine and its own option
    temps = [12.0, 13.0, 14.0]
    assert forecast_temperature(temps=temps, n_hours=2) == [14.0, 14.0]
    assert forecast_temperature(temps=temps, n_hours=2, engine=ForecastRouter.neural, device="cuda") == [15.0, 16.0]

    # Name the engine as configuration does
    assert forecast_temperature(temps=temps, n_hours=1, engine="neural") == [15.0]

    # Check every engine accepts the shared arguments
    _ROUTER.check_engines(reference=forecast_temperature)

    # Done
    print(f"All tests passed for {__file__}")
    return

# Run test when executed directly
if __name__ == "__main__":
    test_file()
```

Callers pick an engine by its route method in code, and by its name in configuration:

```python
# Forecast tomorrow with the network, on the GPU
temps_forecast = forecast_temperature(
    temps=temps,
    n_hours=24,
    engine=ForecastRouter.neural,
    device="cuda",
)

# Forecast with the engine the run's configuration names
temps_forecast = forecast_temperature(temps=temps, n_hours=24, engine=config.engine_forecast)
```

**When not to use it.**
- **A task with one backend gets no router.** Add the router when the second engine arrives, not before.
- **Backends that return different things are modes, not engines.** They get separate functions (see
  [Chapter 5](../chap05_functions.md)).
- **A choice that tweaks one computation is an option, not an engine.** Averaging by mean or by median is an enum
  argument of one function.

**Implementation.** The base class lives with the project's utilities, as `utils/function_router.py`:

```python
# Documentation
"""
Function Router

This file creates a base class for functions with several interchangeable backends, called engines.

A feature with several engines exposes one public function, which routes each call to the chosen engine. A router
subclass lists the engines: each one is a method, named for its engine, that imports the engine's function and returns
it, so a heavy backend loads only when its engine runs. Code names an engine by its route method, which the type
checker and the IDE can see, and configuration names it by the method's name as a string.
"""

# Annotation imports
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import Any, Callable, Dict, Iterable, Iterator, List, Sequence, Set, Tuple

# Regular imports
from inspect import Parameter, isfunction, signature
from typing import Callable, Generic, TypeVar


# Output type every engine of a router returns
Output = TypeVar("Output")

# An engine choice: its route method in code, or its name in configuration
EngineChoice = str | Callable[..., object]


# Route an engine choice to its engine function
class FunctionRouterBase(Generic[Output]):
    """
    Base class for routing an engine choice to its engine function.

    Subclass it with the engines' output type, and define one method per engine, named for the engine, that imports
    the engine's function and returns it.
    """

    # List the engines this router can run
    @classmethod
    def list_engines(cls) -> List[str]:
        """
        List the names of the router's engines.

        --- Returns ---
            Names of the route methods, sorted.
        """

        # Collect the public methods defined on the subclass
        names_engine = sorted(name for name, value in vars(cls).items() if isfunction(value) and name[0] != "_")

        # Return output
        return names_engine

    # Return the function of the chosen engine
    def route(self, engine: EngineChoice) -> Callable[..., Output]:
        """
        Load the chosen engine and return its function.

        --- Arguments ---
        engine
            Engine to load, as its route method or its name.
        --- Returns ---
            The engine's function, ready to call.
        """

        # Name the chosen engine, given by its name or by its route method
        names_engine = self.list_engines()
        name_engine: str | None
        if isinstance(engine, str):
            name_engine = engine
        else:
            name_engine = next((name for name in names_engine if vars(type(self))[name] is engine), None)

        # Fail on an engine this router does not have
        if name_engine is None or name_engine not in names_engine:
            raise ValueError(f"{type(self).__name__} has no engine {engine!r}; its engines are {names_engine}")

        # Load the engine's function
        load_engine: Callable[[], Callable[..., Output]] = getattr(self, name_engine)
        function = load_engine()

        # Return output
        return function

    # Run the chosen engine
    def __call__(self, *args: object, engine: EngineChoice, **kwargs: object) -> Output:
        """
        Run the chosen engine with the given arguments.

        --- Arguments ---
        engine
            Engine to run, as its route method or its name.
        --- Returns ---
            The engine's output.
        """

        # Load and run the engine
        function = self.route(engine=engine)
        output   = function(*args, **kwargs)

        # Return output
        return output

    # Check that every engine accepts the public function's shared arguments
    def check_engines(self, reference: Callable[..., object]) -> None:
        """
        Load every engine and check that it accepts each argument of the public function, other than `engine`.

        --- Arguments ---
        reference
            The public function that routes to these engines.
        """

        # Collect the shared argument names
        kinds_variadic = (Parameter.VAR_POSITIONAL, Parameter.VAR_KEYWORD)
        parameters     = signature(reference).parameters.values()
        names_shared   = [p.name for p in parameters if p.kind not in kinds_variadic and p.name != "engine"]

        # Fail on the first engine missing a shared argument
        for name_engine in self.list_engines():
            parameters_engine = signature(self.route(engine=name_engine)).parameters
            names_missing     = [name for name in names_shared if name not in parameters_engine]
            if names_missing:
                raise TypeError(f"{type(self).__name__} engine {name_engine!r} does not accept {names_missing}")


# ------------------------------------
# --- Test
# ------------------------------------

# Define test
def test_file() -> None:
    """Module-level smoke test."""

    # Import test tools
    import pytest

    # Define two engines that greet by name
    def greet_formal(*, name: str) -> str:
        return f"Good day, {name}."

    def greet_casual(*, name: str, is_excited: bool = False) -> str:
        return f"Hey {name}{'!' if is_excited else '.'}"

    # Define a router over the two engines
    class GreetRouter(FunctionRouterBase[str]):

        # Load the formal engine
        def formal(self) -> Callable[..., str]:
            return greet_formal

        # Load the casual engine
        def casual(self) -> Callable[..., str]:
            return greet_casual

    # Define the public function that routes to them
    def greet(name: str, *, engine: EngineChoice = GreetRouter.formal, **options: object) -> str:
        greeting = router(name=name, engine=engine, **options)
        return greeting

    # Route by method, by name, and with an engine's own option
    router = GreetRouter()
    assert GreetRouter.list_engines() == ["casual", "formal"]
    assert greet(name="Ada") == "Good day, Ada."
    assert greet(name="Ada", engine="casual") == "Hey Ada."
    assert greet(name="Ada", engine=GreetRouter.casual, is_excited=True) == "Hey Ada!"

    # Reject an engine the router does not have
    with pytest.raises(ValueError):
        greet(name="Ada", engine="shouting")
    with pytest.raises(ValueError):
        greet(name="Ada", engine=greet_formal)

    # Accept engines that share the public arguments, and reject one that does not
    router.check_engines(reference=greet)

    class BrokenRouter(FunctionRouterBase[str]):

        # Load an engine that takes no name
        def silent(self) -> Callable[..., str]:
            return lambda: ""

    with pytest.raises(TypeError):
        BrokenRouter().check_engines(reference=greet)

    # Done
    print(f"All tests passed for {__file__}")
    return

# Run test when executed directly
if __name__ == "__main__":
    test_file()
```

*Checked by: review*
