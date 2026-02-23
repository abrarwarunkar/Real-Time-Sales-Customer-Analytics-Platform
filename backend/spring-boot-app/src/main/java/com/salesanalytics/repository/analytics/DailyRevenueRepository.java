package com.salesanalytics.repository.analytics;

import com.salesanalytics.entity.analytics.DailyRevenue;
import org.springframework.data.jpa.repository.JpaRepository;
import java.time.LocalDate;

public interface DailyRevenueRepository extends JpaRepository<DailyRevenue, LocalDate> {
}
