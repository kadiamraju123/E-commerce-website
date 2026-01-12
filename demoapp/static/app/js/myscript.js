$(document).ready(function() {

    // Plus
    $('.plus-cart').click(function() {
        var id = $(this).attr("pid");
        var quantitySpan = $(this).prev('span');

        $.ajax({
            type: "GET",
            url: "/pluscart",
            data: { prod_id: id },
            success: function(data) {
                quantitySpan.text(data.quantity);
                $("#amount").text("Rs. " + data.amount);
                $("#totalamount").text("Rs. " + data.totalamount);
            }
        });
    });

    // Minus
    $('.minus-cart').click(function() {
        var id = $(this).attr("pid");
        var quantitySpan = $(this).next('span');

        $.ajax({
            type: "GET",
            url: "/minuscart",
            data: { prod_id: id },
            success: function(data) {
                quantitySpan.text(data.quantity);
                $("#amount").text("Rs. " + data.amount);
                $("#totalamount").text("Rs. " + data.totalamount);
            }
        });
    });

    // Remove
    $('.remove-cart').click(function(e) {
        e.preventDefault();
        var id = $(this).attr("pid");
        var cartItem = $(this).closest('.cart-item');

        $.ajax({
            type: "GET",
            url: "/removecart",
            data: { prod_id: id },
            success: function(data) {
                cartItem.remove();
                $("#amount").text("Rs. " + data.amount);
                $("#totalamount").text("Rs. " + data.totalamount);

                if (data.amount === 0) {
                    $('.container').html('<h1 class="text-center mb-5">Cart is Empty</h1>');
                }
            }
        });
    });

});
$('.plus-wishlist').click(function () {
    var id = $(this).attr("pid").toString();
    $.ajax({
        type: "GET",
        url: "/pluswishlist",
        data: {
            prod_id: id
        },
        success: function (data) {
            window.location.href = `/product-detail/${id}`;
        }
    });
});

$('.minus-wishlist').click(function () {
    var id = $(this).attr("pid").toString();
    $.ajax({
        type: "GET",
        url: "/minuswishlist",
        data: {
            prod_id: id
        },
        success: function (data) {
            window.location.href = `/product-detail/${id}`;
        }
    });
});

