package com.salesanalytics.controller;

import com.salesanalytics.entity.analytics.DailyRevenue;
import com.salesanalytics.repository.analytics.DailyRevenueRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@RestController
@RequestMapping("/api/analytics")
@RequiredArgsConstructor
public class AnalyticsController {
    private final DailyRevenueRepository dailyRevenueRepository;

    @GetMapping("/daily-revenue")
    public List<DailyRevenue> getDailyRevenue() {
        return dailyRevenueRepository.findAll();
    }

    // For Top Products, we'd query the dim_products/fact_sales tables joined.
    // Simplified for this demo to just revenue.
    @GetMapping("/status")
    public String status() {
        return "Analytics Backend is Running.";
    }
}
