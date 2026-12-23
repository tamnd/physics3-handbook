---
title: Những quan niệm sai
source: content/T1-thermal-physics/09-fridges-and-heat-pumps/06-frg-misconceptions.md
source_hash: "e5d04c30"
translator: agent
reviewed_by: ""
---

Gần như ai cũng có tủ lạnh, và ngày càng nhiều người có bơm nhiệt. Phần lớn ý nghĩ về chúng đến từ căn bếp và phòng bán hàng. Có ý nghĩ đi ngược nguyên lí thứ nhất, có ý nghĩ đi ngược nguyên lí thứ hai. Dưới đây là sáu chỗ hay nhầm, kèm bằng chứng bác bỏ từng chỗ.

::: misconception mis:frg-open-door (Mở cửa tủ lạnh làm mát căn bếp nóng)
Tủ lạnh lấy nhiệt từ không khí ở cửa tủ. Nó trả lượng nhiệt ấy cho chính không khí ấy ở mặt sau, cộng thêm công. Trong căn bếp đóng kín, kết quả thực là một lò sưởi có công suất bằng công suất của tủ lạnh (@sec:frg-backward). Tủ lạnh \qty{100}{W} có $K_\mathrm{fr} = 1{,}5$ lấy \qty{150}{W} từ căn phòng và trả lại \qty{250}{W}. Máy điều hoà làm mát được căn phòng chỉ vì phía nóng của nó nằm ngoài trời.
:::

::: misconception mis:frg-free-energy (Hệ số lớn hơn 1 tức là tạo ra năng lượng từ hư không)
Bơm nhiệt có $K_\mathrm{hp} = 3{,}9$ cho \qty{3.9}{J} nhiệt với mỗi jun điện năng, nhưng \qty{2.9}{J} còn lại đến từ không khí ngoài trời. Nguyên lí thứ nhất đúng ở mọi bước: $Q_\mathrm{h} = Q_\mathrm{c} + W_\mathrm{in}$ (@sec:frg-backward). Trong @ex:frg-saved, hệ thống 372 lấy từ không khí \qty{14513}{kW.h} trong tổng số \qty{19481}{kW.h}. Bơm nhiệt chuyển năng lượng, và không tạo ra chút nào.
:::

::: misconception mis:frg-cold-air (Không khí lạnh không còn nhiệt để bơm)
Không khí ở \qty{-5}{°C} vẫn ở \qty{268}{K}, cao hơn nhiều so với độ không tuyệt đối, và các phân tử của nó vẫn mang năng lượng. Bơm nhiệt lấy được nhiệt từ nó, miễn là dàn lạnh còn lạnh hơn nữa. Giới hạn của @eq:frg-hp-limit giảm khi không khí lạnh đi, nhưng không bao giờ giảm tới 1 (@sec:frg-carnot-limits). Vào ngày lạnh nhất, trung bình \qty{-1.8}{°C}, hệ thống 372 vẫn cho 2,59 jun nhiệt với mỗi jun (@sec:frg-real).
:::

::: misconception mis:frg-makes-cold (Tủ lạnh tạo ra cái lạnh và bơm nó vào khoang tủ)
Không có thứ "cái lạnh" nào để bơm. Tủ lạnh lấy nhiệt ra khỏi khoang tủ, và trả nhiệt ấy cùng với công cho căn bếp qua các dàn ở mặt sau. Chất lỏng sôi trong dàn bay hơi vì áp suất ở đó thấp, và sự sôi lấy nhiệt từ khoang tủ (@sec:frg-vapour-compression). Hãy chạm vào mặt sau của tủ lạnh đang chạy: nó ấm, vì nhiệt đi ra ở đó.
:::

::: misconception mis:frg-hot-water (Nước nóng hơn sưởi ấm ngôi nhà tốt hơn)
Nước nóng hơn sưởi ấm căn phòng nhanh hơn, nhưng tốn nhiều công hơn cho mỗi jun. Nhiệt độ dòng nước cao hơn làm tăng độ nâng, và hệ số giảm theo (@sec:frg-carnot-limits). Trong ngày mô hình của @sec:frg-real, nước ở \qty{55}{°C} cần \qty{62.9}{kW.h} cho cùng lượng nhiệt mà nước ở \qty{35}{°C} chỉ cần \qty{47.3}{kW.h}. Bộ tản nhiệt lớn và sàn ấm cho phép nước giữ ở mức mát.
:::

::: misconception mis:frg-above-one (Hệ số hiệu năng không thể lớn hơn 1)
Giới hạn ấy thuộc về hiệu suất, đại lượng so công ra của động cơ với nhiệt lượng vào. Tủ lạnh hay bơm nhiệt so một nhiệt lượng với công vào, và nhiệt lượng nó chuyển có thể gấp mấy lần công (@sec:frg-backward). Các bơm nhiệt trên heatpumpmonitor.org có trung vị 3,94 trong một năm, và ngay cả tủ lạnh nhà bếp của @lab:frg-fridge-cop cũng đạt 1,6. Với bơm nhiệt, hệ số không bao giờ dưới 1, vì $K_\mathrm{hp} = K_\mathrm{fr} + 1$ theo @eq:frg-plus-one và $K_\mathrm{fr}$ không bao giờ âm.
:::
