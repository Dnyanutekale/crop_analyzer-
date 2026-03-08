"""
logic/report_generator.py

Exports farm analysis logic as a beautiful PDF using Reportlab.
"""

import os
from datetime import datetime

class ReportGenerator:
    """Handles PDF export of crop analysis data."""
    
    def export_pdf(self, data: dict, output_path: str) -> tuple[bool, str]:
        """
        Generate PDF report from analysis dict.
        data dict structure:
        {
          "location": "...", "soil": "...", "season": "...", "rain": "...", "temp": "...",
          "water_avail": "...",
          "crops": [{"crop": ..., "score": ..., "expected_yield": ..., "rotation": [...], "reason": ...}, ...],
          "risk": {"risk_level": ..., "risk_score": ..., "warnings": [...], "irrigation": ...}
        }
        """
        try:
            from reportlab.lib.pagesizes import A4
            from reportlab.lib import colors
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.units import cm
            from reportlab.platypus import (
                SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, PageBreak
            )
            from reportlab.lib.enums import TA_CENTER
        except ImportError:
            return False, "ReportLab not installed. Please run: pip install reportlab"

        try:
            doc = SimpleDocTemplate(
                output_path,
                pagesize=A4,
                leftMargin=1.5*cm, rightMargin=1.5*cm,
                topMargin=2*cm, bottomMargin=2*cm,
            )
            
            styles = getSampleStyleSheet()
            
            # Custom Styles
            title_style = ParagraphStyle(
                'TitleStyle', parent=styles['Title'],
                fontSize=20, textColor=colors.HexColor("#2E7D32"),
                spaceAfter=10, alignment=TA_CENTER
            )
            subtitle_style = ParagraphStyle(
                'SubTitle', parent=styles['Normal'],
                fontSize=10, textColor=colors.HexColor("#555555"),
                spaceAfter=20, alignment=TA_CENTER
            )
            heading_style = ParagraphStyle(
                'HeadingStyle', parent=styles['Heading2'],
                fontSize=14, textColor=colors.HexColor("#1b5e20"),
                spaceBefore=15, spaceAfter=8
            )
            body_style = ParagraphStyle(
                'BodyStyle', parent=styles['Normal'],
                fontSize=11, leading=16, spaceAfter=6, textColor=colors.HexColor("#333333")
            )
            bullet_style = ParagraphStyle(
                'BulletStyle', parent=body_style, leftIndent=15, spaceAfter=4
            )
            
            story = []
            
            # --- Header ---
            story.append(Paragraph("Smart Crop & Weather Analysis Report", title_style))
            dt = datetime.now().strftime("%B %d, %Y - %I:%M %p")
            loc = data.get("location", "Unknown Location")
            story.append(Paragraph(f"Generated for {loc} on {dt}", subtitle_style))
            story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#4CAF50"), spaceAfter=15))
            
            # --- Farm Profile ---
            story.append(Paragraph("Farm Profile Inputs", heading_style))
            
            prof_data = [
                ["Location", data.get("location")],
                ["Soil Type", data.get("soil")],
                ["Season", data.get("season")],
                ["Rainfall", f"{data.get('rain')} mm"],
                ["Temperature", f"{data.get('temp')} °C"],
                ["Water Availability", data.get("water_avail")]
            ]
            t_prof = Table(prof_data, colWidths=[6*cm, 10*cm])
            t_prof.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (0,-1), colors.HexColor("#e8f5e9")),
                ('TEXTCOLOR', (0,0), (0,-1), colors.HexColor("#2e7d32")),
                ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                ('FONTNAME', (0,0), (0,-1), 'Helvetica-Bold'),
                ('BOTTOMPADDING', (0,0), (-1,-1), 8),
                ('TOPPADDING', (0,0), (-1,-1), 8),
                ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#c8e6c9"))
            ]))
            story.append(t_prof)
            story.append(Spacer(1, 15))
            
            # --- Weather Risk ---
            story.append(Paragraph("Weather Risk & Advice", heading_style))
            risk_data = data.get("risk", {})
            r_level = risk_data.get("risk_level", "Unknown")
            r_color = "#f44336" if r_level == "High" else "#ff9800" if r_level == "Medium" else "#4caf50"
            
            story.append(Paragraph(
                f"<b>Risk Level:</b> <font color='{r_color}'><b>{r_level}</b></font> "
                f"(Score: {risk_data.get('risk_score', 0)}/100)", body_style
            ))
            
            story.append(Paragraph("<b>Warnings:</b>", body_style))
            for w in risk_data.get("warnings", []):
                story.append(Paragraph(f"• {w}", bullet_style))
                
            story.append(Spacer(1, 8))
            story.append(Paragraph(f"<b>Irrigation Advice:</b> {risk_data.get('irrigation', 'N/A')}", body_style))
            story.append(Spacer(1, 15))
            
            # --- Top Crop Recommendations ---
            story.append(Paragraph("Top Crop Recommendations", heading_style))
            
            crops = data.get("crops", [])
            if not crops:
                story.append(Paragraph("No highly suitable crops found for these parameters.", body_style))
            else:
                crop_table = [["Rank", "Crop", "Suitability", "Expected Yield", "Crop Rotation Options"]]
                for i, c in enumerate(crops[:5], 1): # Top 5
                    crop_table.append([
                        str(i),
                        c.get("crop"),
                        f"{c.get('score')}%",
                        c.get("expected_yield"),
                        ", ".join(c.get("rotation", []))
                    ])
                
                t_crop = Table(crop_table, colWidths=[1.5*cm, 3.5*cm, 2.5*cm, 3.5*cm, 6*cm])
                t_crop.setStyle(TableStyle([
                    ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#2e7d32")),
                    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
                    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
                    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
                    ('BOTTOMPADDING', (0,0), (-1,-1), 6),
                    ('TOPPADDING', (0,0), (-1,-1), 6),
                    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#c8e6c9")),
                    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor("#f1f8e9"), colors.white])
                ]))
                story.append(t_crop)
                
                story.append(Spacer(1, 15))
                story.append(Paragraph("<b>Detailed Reasoning:</b>", body_style))
                for c in crops[:5]:
                    story.append(Paragraph(
                        f"<b>{c['crop']}:</b> {c.get('reason', '')}", bullet_style
                    ))

            # --- Footer ---
            story.append(Spacer(1, 20))
            story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#cccccc"), spaceBefore=15))
            story.append(Paragraph("Report generated by Professional AI Smart Crop Analyzer", subtitle_style))
            
            doc.build(story)
            return True, f"PDF exported successfully to {output_path}"
            
        except Exception as e:
            return False, f"Error generating PDF: {e}"
