package com.salesanalytics.service;

import com.salesanalytics.entity.*;
import com.salesanalytics.repository.*;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.util.List;

@Service
@RequiredArgsConstructor
public class OrderService {
    private final OrderRepository orderRepository;
    private final CustomerRepository customerRepository;
    private final ProductRepository productRepository;

    @Transactional
    public Order createOrder(Long customerId, List<Long> productIds) {
        if (customerId == null) {
            throw new IllegalArgumentException("Customer ID cannot be null");
        }
        Customer customer = customerRepository.findById(customerId)
                .orElseThrow(() -> new RuntimeException("Customer not found"));

        Order order = new Order();
        order.setCustomer(customer);
        order.setStatus("COMPLETED");

        BigDecimal total = BigDecimal.ZERO;

        for (Long pid : productIds) {
            if (pid == null) {
                continue; // Skip null product IDs
            }
            Product p = productRepository.findById(pid)
                    .orElseThrow(() -> new RuntimeException("Product not found"));

            OrderItem item = new OrderItem();
            item.setOrder(order);
            item.setProduct(p);
            item.setQuantity(1);
            item.setPrice(p.getPrice());

            order.getItems().add(item);
            total = total.add(p.getPrice());
        }

        order.setTotalAmount(total);
        return orderRepository.save(order);
    }
}
