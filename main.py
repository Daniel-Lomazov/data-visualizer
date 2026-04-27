from __init__ import plot_array, get_array


if __name__ == "__main__":
    n = 50
    arr = get_array(n)
    plot_array(arr)

    # plot_array(
    #     arr,
    #     normalizer=LogNormalizer(),
    #     combine_strategy=SaturationStrategy(),
    # )

    # mapper = ComplexColorMapper(
    #     normalizer=RationalNormalizer(r0=1.0),
    #     combine_strategy=ValueStrategy(),
    # )

    # plotter = ComplexArrayPlotter(mapper)
    # plotter.compare(arr)