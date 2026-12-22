def recommend_reorder(df):

    print("\nREORDER RECOMMENDATIONS")
    print("-----------------------")

    for _, product in df.iterrows():

        if product["quantity"] <= product["reorder_level"]:

            reorder_quantity = (
                product["reorder_level"] * 2
                - product["quantity"]
            )

            print(
                f"{product['product_name']}: "
                f"Order {reorder_quantity} units"
            )