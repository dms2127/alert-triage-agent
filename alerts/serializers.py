from .models import Alert
from rest_framework import serializers


class AlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alert

        fields = [
            "id",
            "external_id",
            "source_ip",
            "event_type",
            "message",
            "status",
            "severity",
            "summary",
            "created_at",
            "updated_at"
        ]

        read_only_fields = [
            "id",
            "status",
            "severity",
            "summary",
            "created_at",
            "updated_at"
        ]