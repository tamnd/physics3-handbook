---
title: Các quan niệm sai
source: content/F6-data-analysis-for-physicists/03-fitting-nonlinear-models/07-nlf-misconceptions.md
source_hash: "1663c6fb"
translator: agent:m1ch08
reviewed_by: ""
---

Ba ý tưởng sai về phép khớp phi tuyến, mỗi ý tưởng đi kèm bằng chứng của chương này chống lại nó.

::: misconception mis:nlf-converged (Phép khớp đã hội tụ, nên nó đã tìm ra các tham số tốt nhất)
Hội tụ chỉ có nghĩa là các bước đã trở nên rất nhỏ, không hơn (@sec:nlf-traps). LM hội tụ từ $f = 3.5$ Hz trên hàm sin tắt dần mà không báo lỗi nào, với khi bình phương lớn gấp 38 lần mức đúng. Gauss-Newton hội tụ trên MGH09 về một cực tiểu giả có một cực nằm giữa hai số đọc. Tổng bình phương của nó chỉ lớn hơn giá trị được chứng nhận 38% (@sec:nlf-nist). Hãy xuất phát từ vật lí, khớp từ nhiều điểm xuất phát, và vẽ đường cong cả ở giữa các số đọc.
:::

::: misconception mis:nlf-printed-error (Độ bất định mà chương trình in ra đúng với mọi mô hình)
Chương trình in ra căn bậc hai của đường chéo của $(\mathsf{J}^\mathsf{T}\mathsf{J})^{-1}$, có nhân hệ số hoặc không. Đó là độ bất định của các tham số nếu mô hình đúng và lòng chảo của $\chi^2$ là một paraboloid (@sec:nlf-covariance). Với Eckerle4, phần dư tạo thành 7 chuỗi trong khi chờ đợi 12 chuỗi, nên các độ bất định đã nhân hệ số đo độ lệch của một vạch Gauss so với dữ liệu. Trong thí nghiệm với chiếc ly, mô hình của đỉnh đặt $f_0$ thấp đi 0,08 Hz, nhiều hơn độ bất định 0,05 Hz được in ra (@sec:nlf-resonance-lab). Ngay cả cực tiểu giả của hàm sin tắt dần cũng có độ bất định đi kèm, $f = 3.469 \pm 0.041$ Hz (@sec:nlf-traps).
:::

::: misconception mis:nlf-more-parameters (Thêm tham số luôn cho mô hình tốt hơn)
Thêm một tham số không bao giờ làm tăng $\chi^2$ nhỏ nhất khi mô hình cũ là một trường hợp riêng của mô hình mới. Nhưng một $\chi^2$ thấp hơn có thể đến từ việc khớp cả nhiễu. MGH09 có bốn tham số cho 11 số đọc, và dữ liệu chỉ xác định tốt được $b_1$. Độ lệch chuẩn của $b_2 = 0.191$ là 0,196, và hệ số tương quan của nó với $b_4$ là 0,989. Một mô hình linh hoạt cũng có thể tìm ra cực tiểu giả, như cái cực ở @sec:nlf-traps. F2 thử thêm một tham số bằng $\Delta\chi^2$ (@sec:gof-model-choice), và Chương 10 so sánh các mô hình bằng định lí Wilks, hệ số Bayes và các tiêu chuẩn thông tin.
:::
