$(document).ready(function() {
    // Plus button
    $('.plus-cart').click(function() {
        var id = $(this).attr("pid");
        var eml = $(this).closest(".row").find(".quantity")[0];

        $.ajax({
            type: "GET",
            url: "/pluscart/",
            data: { prod_id: id },
            success: function(data) {
                eml.innerText = data.quantity;
                $("#amount").text("Rs. " + data.amount);
                $("#totalamount").text("Rs. " + data.totalamount);
            },
            error: function(err) { console.error(err); }
        });
    });

    // Minus button
    $('.minus-cart').click(function() {
        var id = $(this).attr("pid");
        var eml = $(this).closest(".row").find(".quantity")[0];

        $.ajax({
            type: "GET",
            url: "/minuscart/",
            data: { prod_id: id },
            success: function(data) {
                eml.innerText = data.quantity;
                $("#amount").text("Rs. " + data.amount);
                $("#totalamount").text("Rs. " + data.totalamount);
            },
            error: function(err) { console.error(err); }
        });
    });

    // Remove button
    $('.remove-cart').click(function() {
        var id = $(this).attr("paid");
        var row = $(this).closest(".row");

        $.ajax({
            type: "GET",
            url: "/removecart/",
            data: { prod_id: id },
            success: function(data) {
                row.remove();
                $("#amount").text("Rs. " + data.amount);
                $("#totalamount").text("Rs. " + data.totalamount);
            },
            error: function(err) { console.error(err); }
        });
    });
});
