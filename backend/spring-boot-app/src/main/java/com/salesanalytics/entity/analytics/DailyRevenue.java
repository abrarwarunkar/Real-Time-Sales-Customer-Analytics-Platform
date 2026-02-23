package com.salesanalytics.entity.analytics;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Id;
import jakarta.persistence.Table;
import lombok.Data;
import java.math.BigDecimal;
import java.time.LocalDate;

@Entity
@Data
@Table(name = "daily_revenue", schema = "analytics")
public class DailyRevenue {
    @Id
    private LocalDate date;

    @Column(name = "total_revenue")
    private BigDecimal totalRevenue;
}
