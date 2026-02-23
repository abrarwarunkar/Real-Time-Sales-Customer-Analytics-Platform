package com.salesanalytics.controller;

import com.salesanalytics.dto.OrderRequest;
import com.salesanalytics.entity.Order;
import com.salesanalytics.service.OrderService;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/orders")
@RequiredArgsConstructor
public class OrderController {
    private final OrderService orderService;

    @PostMapping
    public Order createOrder(@RequestBody OrderRequest request) {
        return orderService.createOrder(request.getCustomerId(), request.getProductIds());
    }
}
